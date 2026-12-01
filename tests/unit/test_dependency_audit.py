from __future__ import annotations

import json
import os
import shutil
import subprocess  # ruff: ignore[suspicious-subprocess-import] - fixed argv; no shell.
import sys
from pathlib import Path
from typing import cast

import pytest

ROOT = Path(__file__).parents[2]
SCRIPTS = ("audit_dependencies.sh", "compare_dependency_audits.py")

FAKE_UV = """#!/bin/sh
case "$1" in
  export)
    expected="export --locked --all-groups --all-extras --no-emit-project"
    expected="$expected --format requirements-txt"
    test "$*" = "$expected" || exit 99
    printf 'fixture==1.0 --hash=sha256:fixture\n'
    exit "$EXPORT_STATUS"
    ;;
  run)
    expected="run --frozen --no-sync python -I -m pip_audit --strict --disable-pip"
    expected="$expected --require-hashes --progress-spinner off"
    expected="$expected --requirement /dev/stdin"
    test "$*" = "$expected" || exit 98
    read -r requirement
    test "$requirement" = "fixture==1.0 --hash=sha256:fixture" || exit 97
    exit "$AUDIT_STATUS"
    ;;
  *) exit 96 ;;
esac
"""

# Export prints the checkout's side name; the auditor reports that side's fixture.
FAKE_BASE_UV = """#!/bin/sh
audit="run --frozen --no-sync python -I -m pip_audit --strict --disable-pip"
audit="$audit --require-hashes --progress-spinner off --requirement /dev/stdin"
audit="$audit --format json --aliases on --desc off --output"
compare="run --frozen --no-sync python -I scripts/compare_dependency_audits.py"
export="export --locked --all-groups --all-extras --no-emit-project"
case "$*" in
  "$export --format requirements-txt")
    cat side
    if test "$(cat side)" = base; then exit "${BASE_EXPORT_STATUS:-0}"; fi
    ;;
  "$compare "*)
    shift 4
    exec "$REAL_PYTHON" "$@"
    ;;
  "$audit "*)
    for output; do :; done
    read -r side
    echo "$side" >> "$FIXTURES/audited"
    if test -f "$FIXTURES/$side.json"; then cp "$FIXTURES/$side.json" "$output"; fi
    exit "$(cat "$FIXTURES/$side.status")"
    ;;
  *) exit 96 ;;
esac
"""

# Package name -> (version, [(vulnerability id, aliases)]).
Report = dict[str, tuple[str, list[tuple[str, list[str]]]]]


def report(findings: Report) -> str:
    return json.dumps(
        {
            "dependencies": [
                {
                    "name": name,
                    "version": version,
                    "vulns": [
                        {"id": vuln, "fix_versions": [], "aliases": aliases}
                        for vuln, aliases in vulns
                    ],
                }
                for name, (version, vulns) in findings.items()
            ],
            "fixes": [],
        }
    )


def install(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, stub: str) -> None:
    executable = tmp_path / "bin" / "uv"
    executable.parent.mkdir()
    _ = executable.write_text(stub)
    executable.chmod(0o700)
    monkeypatch.setenv("PATH", f"{executable.parent}{os.pathsep}{os.environ['PATH']}")


def run_audit(checkout: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["/bin/bash", "scripts/audit_dependencies.sh"],
        cwd=checkout,
        check=False,
        capture_output=True,
        text=True,
    )


@pytest.fixture(params=[None, ""], ids=["unset", "empty"])
def full_audit(
    request: pytest.FixtureRequest, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    install(tmp_path, monkeypatch, FAKE_UV)
    audit_base = cast("str | None", request.param)
    if audit_base is None:
        monkeypatch.delenv("AUDIT_BASE", raising=False)
    else:
        monkeypatch.setenv("AUDIT_BASE", audit_base)


@pytest.mark.usefixtures("full_audit")
@pytest.mark.parametrize(
    ("export_status", "audit_status", "expected"),
    [(0, 0, 0), (7, 0, 7), (0, 1, 1), (0, 9, 9)],
)
def test_audit_preserves_export_and_scanner_failures(
    monkeypatch: pytest.MonkeyPatch,
    export_status: int,
    audit_status: int,
    expected: int,
) -> None:
    monkeypatch.setenv("EXPORT_STATUS", str(export_status))
    monkeypatch.setenv("AUDIT_STATUS", str(audit_status))
    result = run_audit(ROOT)
    assert result.returncode == expected, result.stdout + result.stderr


@pytest.fixture
def checkout(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    install(tmp_path, monkeypatch, FAKE_BASE_UV)
    fixtures = tmp_path / "fixtures"
    fixtures.mkdir()
    monkeypatch.setenv("FIXTURES", str(fixtures))
    monkeypatch.setenv("REAL_PYTHON", sys.executable)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("AUDIT_BASE", "HEAD")
    repository = tmp_path / "repository"
    (repository / "scripts").mkdir(parents=True)
    for name in SCRIPTS:
        _ = shutil.copy(ROOT / "scripts" / name, repository / "scripts" / name)
    _ = (repository / "side").write_text("base\n")
    for variable in ("GIT_AUTHOR", "GIT_COMMITTER"):
        monkeypatch.setenv(f"{variable}_NAME", "Audit")
        monkeypatch.setenv(f"{variable}_EMAIL", "audit@example.invalid")
    _ = subprocess.run(
        ["/usr/bin/env", "git", "init", "--quiet"], cwd=repository, check=True
    )
    _ = subprocess.run(["/usr/bin/env", "git", "add", "."], cwd=repository, check=True)
    _ = subprocess.run(
        ["/usr/bin/env", "git", "commit", "--quiet", "--message", "base"],
        cwd=repository,
        check=True,
    )
    _ = (repository / "side").write_text("head\n")
    return repository


def side(name: str, status: int, findings: Report | str | None) -> None:
    fixtures = Path(os.environ["FIXTURES"])
    _ = (fixtures / f"{name}.status").write_text(f"{status}\n")
    if findings is not None:
        content = findings if isinstance(findings, str) else report(findings)
        _ = (fixtures / f"{name}.json").write_text(content)


def audited() -> list[str]:
    log = Path(os.environ["FIXTURES"]) / "audited"
    return log.read_text().split() if log.exists() else []


def assert_clean(checkout: Path) -> None:
    worktrees = subprocess.run(
        ["/usr/bin/env", "git", "worktree", "list", "--porcelain"],
        cwd=checkout,
        check=True,
        capture_output=True,
        text=True,
    )
    assert worktrees.stdout.count("worktree ") == 1, worktrees.stdout


URLLIB3_PYSEC: Report = {"urllib3": ("2.0.0", [("PYSEC-1", ["GHSA-a", "CVE-1"])])}


def test_clean_head_skips_base_audit(checkout: Path) -> None:
    side("head", 0, {"urllib3": ("2.0.0", [])})
    result = run_audit(checkout)
    assert result.returncode == 0, result.stdout + result.stderr
    assert audited() == ["head"]


def test_vulnerability_at_base_and_head_warns(checkout: Path) -> None:
    side("head", 1, URLLIB3_PYSEC)
    side("base", 1, URLLIB3_PYSEC)
    result = run_audit(checkout)
    assert result.returncode == 0, result.stdout + result.stderr
    assert audited() == ["head", "base"]
    assert "::warning title=Pre-existing dependency advisory::PYSEC-1" in result.stdout
    assert "in urllib3 2.0.0 is also present at AUDIT_BASE" in result.stdout
    assert "does not block this change" in result.stdout
    assert "::error" not in result.stdout
    assert_clean(checkout)


def test_duplicate_findings_report_once(checkout: Path) -> None:
    pysec = ("PYSEC-1", ["GHSA-a", "CVE-1"])
    side("head", 1, {"urllib3": ("2.0.0", [pysec, ("PYSEC-1", ["CVE-1", "GHSA-a"])])})
    side("base", 1, {"urllib3": ("2.0.0", [pysec, ("GHSA-new", [])])})
    result = run_audit(checkout)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.count("::warning") == 1, result.stdout


def test_vulnerability_only_at_head_fails(checkout: Path) -> None:
    side(
        "head",
        1,
        {
            **URLLIB3_PYSEC,
            "Jinja2": ("3.0.0", [("GHSA-new", [])]),
        },
    )
    side("base", 1, URLLIB3_PYSEC)
    result = run_audit(checkout)
    assert result.returncode == 1, result.stdout + result.stderr
    assert "::warning title=Pre-existing dependency advisory::PYSEC-1" in result.stdout
    assert (
        "::error title=Dependency advisory::GHSA-new in jinja2 3.0.0 "
        "is not present at AUDIT_BASE."
    ) in result.stdout
    assert_clean(checkout)


def test_same_id_in_another_package_is_new(checkout: Path) -> None:
    side("head", 1, {"requests": ("2.0.0", [("PYSEC-1", [])])})
    side("base", 1, URLLIB3_PYSEC)
    result = run_audit(checkout)
    assert result.returncode == 1, result.stdout + result.stderr
    assert "PYSEC-1 in requests 2.0.0 is not present" in result.stdout


ALIASED_BASES: list[Report] = [
    {"urllib3": ("2.0.0", [("GHSA-a", ["PYSEC-1"])])},
    {"urllib3": ("2.0.0", [("GHSA-b", ["CVE-1"])])},
    {"URLLib3": ("2.0.0", [("GHSA-a", [])])},
]


@pytest.mark.parametrize("base", ALIASED_BASES)
def test_aliased_vulnerability_is_preexisting(checkout: Path, base: Report) -> None:
    side("head", 1, URLLIB3_PYSEC)
    side("base", 1, base)
    result = run_audit(checkout)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "PYSEC-1 (CVE-1, GHSA-a) in urllib3 2.0.0 is also present" in result.stdout


def test_vulnerability_at_another_version_is_preexisting(checkout: Path) -> None:
    side("head", 1, {"urllib3": ("2.0.1", [("PYSEC-1", [])])})
    side("base", 1, {"urllib3": ("1.26.0", [("PYSEC-1", [])])})
    result = run_audit(checkout)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "PYSEC-1 in urllib3 2.0.1 is also present" in result.stdout


def assert_failed_closed(result: subprocess.CompletedProcess[str], reason: str) -> None:
    assert result.returncode == 1, result.stdout + result.stderr
    assert f"::error title=Cannot audit AUDIT_BASE::{reason}" in result.stdout
    assert "failing on every dependency advisory" in result.stdout
    assert (
        "::error title=Dependency advisory::PYSEC-1 (CVE-1, GHSA-a) in urllib3 "
        "2.0.0 was found."
    ) in result.stdout
    assert "::warning" not in result.stdout


def test_unknown_base_fails_closed(
    checkout: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("AUDIT_BASE", "0" * 40)
    side("head", 1, URLLIB3_PYSEC)
    side("base", 1, URLLIB3_PYSEC)
    result = run_audit(checkout)
    assert_failed_closed(result, "cannot read base.json")
    assert "fatal:" in result.stderr
    assert audited() == ["head"]
    assert_clean(checkout)


def test_base_export_failure_fails_closed(
    checkout: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("BASE_EXPORT_STATUS", "2")
    side("head", 1, URLLIB3_PYSEC)
    side("base", 1, URLLIB3_PYSEC)
    result = run_audit(checkout)
    assert_failed_closed(result, "cannot read base.json")
    assert audited() == ["head"]
    assert_clean(checkout)


@pytest.mark.parametrize(
    ("status", "findings", "reason"),
    [
        (1, None, "cannot read base.json"),
        (2, URLLIB3_PYSEC, "cannot read base.json"),
        (1, "not json", "cannot read base.json"),
        (1, '{"dependencies": {}}', "report dependencies is not an array"),
        (1, '[{"name": "x"}]', "report is not an object"),
        (
            1,
            '{"dependencies": [{"name": "x", "skip_reason": "not on PyPI"}]}',
            "x was not audited: not on PyPI",
        ),
        (
            1,
            '{"dependencies": [{"name": "x", "version": "1", "vulns": [{"id": "A"}]}]}',
            "A aliases is not an array",
        ),
    ],
)
def test_unauditable_base_report_fails_closed(
    checkout: Path, status: int, findings: str | Report | None, reason: str
) -> None:
    side("head", 1, URLLIB3_PYSEC)
    side("base", status, findings)
    result = run_audit(checkout)
    assert_failed_closed(result, reason)
    assert audited() == ["head", "base"]
    assert_clean(checkout)


@pytest.mark.parametrize(
    ("status", "findings", "expected"),
    [
        (1, None, 1),
        (9, URLLIB3_PYSEC, 9),
    ],
)
def test_head_audit_failure_ignores_base(
    checkout: Path, status: int, findings: Report | None, expected: int
) -> None:
    side("head", status, findings)
    side("base", 1, URLLIB3_PYSEC)
    result = run_audit(checkout)
    assert result.returncode == expected, result.stdout + result.stderr
    assert audited() == ["head"]


@pytest.mark.parametrize(
    ("findings", "reason"),
    [
        (
            '{"dependencies": [{"name": "x", "skip_reason": "not on PyPI"}]}',
            "x was not audited: not on PyPI",
        ),
        (
            '{"dependencies": [{"name": "x", "version": "1", "vulns": []}]}',
            "pip-audit reported no finding.",
        ),
        ('{"dependencies": [{"name": "x", "vulns": []}]}', "x version is not"),
        ('{"dependencies": [{"name": "x", "version": "1"}]}', "x vulnerabilities is"),
        ('{"dependencies": [{"name": ""}]}', "dependency name is not"),
        ('{"dependencies": [[]]}', "dependency is not an object"),
        (
            '{"dependencies": [{"name": "x", "version": "1", "vulns": [1]}]}',
            "x vulnerability is not an object",
        ),
        (
            '{"dependencies": [{"name": "x", "version": "1", "vulns": [{"id": 1}]}]}',
            "x vulnerability id is not",
        ),
        (
            (
                '{"dependencies": [{"name": "x", "version": "1",'
                ' "vulns": [{"id": "A", "aliases": [2]}]}]}'
            ),
            "A alias is not",
        ),
    ],
)
def test_head_non_vulnerability_failure_fails(
    checkout: Path, findings: str, reason: str
) -> None:
    side("head", 1, findings)
    side("base", 1, findings)
    result = run_audit(checkout)
    assert result.returncode == 1, result.stdout + result.stderr
    assert f"::error title=Dependency audit failed::{reason}" in result.stdout
    assert audited() == ["head", "base"]
