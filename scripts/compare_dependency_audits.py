"""Fail on dependency advisories that the base commit's dependencies lack."""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import cast

PREEXISTING = "::warning title=Pre-existing dependency advisory::"
NOT_BLOCKING = "is also present at AUDIT_BASE; it does not block this change."
BASE_UNAVAILABLE = "::error title=Cannot audit AUDIT_BASE::"


class AuditReportError(ValueError):
    """A pip-audit report is missing, malformed, or incomplete."""


@dataclass(frozen=True)
class Finding:
    """One known vulnerability in one locked package."""

    package: str
    version: str
    vulnerability: str
    ids: frozenset[str]

    def describe(self) -> str:
        """Name the vulnerability, its aliases, and the affected package.

        Returns:
            A one-line description.

        """
        aliases = sorted(self.ids - {self.vulnerability})
        known_as = f" ({', '.join(aliases)})" if aliases else ""
        return f"{self.vulnerability}{known_as} in {self.package} {self.version}"


def mapping(value: object, context: str) -> dict[str, object]:
    """Require a JSON object.

    Returns:
        The object.

    Raises:
        AuditReportError: The value is not an object.

    """
    if not isinstance(value, dict):
        msg = f"{context} is not an object"
        raise AuditReportError(msg)
    return cast("dict[str, object]", value)


def sequence(value: object, context: str) -> list[object]:
    """Require a JSON array.

    Returns:
        The array.

    Raises:
        AuditReportError: The value is not an array.

    """
    if not isinstance(value, list):
        msg = f"{context} is not an array"
        raise AuditReportError(msg)
    return cast("list[object]", value)


def text(value: object, context: str) -> str:
    """Require a non-empty JSON string.

    Returns:
        The string.

    Raises:
        AuditReportError: The value is not a non-empty string.

    """
    if not isinstance(value, str) or not value:
        msg = f"{context} is not a non-empty string"
        raise AuditReportError(msg)
    return value


def normalize(name: str) -> str:
    """Normalize a package name as PEP 503 specifies.

    Returns:
        The normalized name.

    """
    return re.sub(r"[-_.]+", "-", name).lower()


def vulnerability(package: str, version: str, value: object) -> Finding:
    """Read one vulnerability with every identifier pip-audit knows for it.

    Returns:
        The finding.

    """
    entry = mapping(value, f"{package} vulnerability")
    primary = text(entry.get("id"), f"{package} vulnerability id")
    aliases = sequence(entry.get("aliases"), f"{primary} aliases")
    ids = {primary, *(text(alias, f"{primary} alias") for alias in aliases)}
    return Finding(package, version, primary, frozenset(ids))


def dependency(value: object) -> list[Finding]:
    """Read one audited dependency.

    Returns:
        Its vulnerabilities.

    Raises:
        AuditReportError: pip-audit skipped the dependency.

    """
    entry = mapping(value, "dependency")
    package = normalize(text(entry.get("name"), "dependency name"))
    if "skip_reason" in entry:
        msg = f"{package} was not audited: {entry['skip_reason']}"
        raise AuditReportError(msg)
    version = text(entry.get("version"), f"{package} version")
    vulns = sequence(entry.get("vulns"), f"{package} vulnerabilities")
    return [vulnerability(package, version, vuln) for vuln in vulns]


def load(path: Path) -> list[Finding]:
    """Read every finding from a pip-audit JSON report.

    Returns:
        The distinct findings, in report order.

    Raises:
        AuditReportError: The report cannot be read or has an unexpected shape.

    """
    try:
        raw = cast("object", json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError) as error:
        msg = f"cannot read {path.name}: {error}"
        raise AuditReportError(msg) from error
    report = mapping(raw, "report")
    dependencies = sequence(report.get("dependencies"), "report dependencies")
    findings = (finding for entry in dependencies for finding in dependency(entry))
    return list(dict.fromkeys(findings))


def preexisting(finding: Finding, base: list[Finding]) -> bool:
    """Match by package and any shared identifier, ignoring the version.

    Returns:
        Whether the base has the same vulnerability in the same package.

    """
    return any(
        known.package == finding.package and bool(known.ids & finding.ids)
        for known in base
    )


def compare(head: list[Finding], base: list[Finding] | None) -> int:
    """Warn about inherited advisories and fail on new ones.

    Returns:
        One when any finding is new or the base is unknown; otherwise zero.

    """
    failed = False
    for finding in head:
        if base is not None and preexisting(finding, base):
            print(f"{PREEXISTING}{finding.describe()} {NOT_BLOCKING}")
            continue
        failed = True
        origin = "is not present at AUDIT_BASE" if base is not None else "was found"
        print(f"::error title=Dependency advisory::{finding.describe()} {origin}.")
    return int(failed)


def main(head_path: Path, base_path: Path) -> int:
    """Compare the head and base audit reports.

    Returns:
        The audit exit status.

    """
    try:
        head = load(head_path)
    except AuditReportError as error:
        print(f"::error title=Dependency audit failed::{error}")
        return 1
    if not head:
        print("::error title=Dependency audit failed::pip-audit reported no finding.")
        return 1
    try:
        base = load(base_path)
    except AuditReportError as error:
        print(f"{BASE_UNAVAILABLE}{error}; failing on every dependency advisory.")
        base = None
    return compare(head, base)


if __name__ == "__main__":
    raise SystemExit(main(Path(sys.argv[1]), Path(sys.argv[2])))
