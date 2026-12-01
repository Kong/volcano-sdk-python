# Quality policy

`uv run --locked poe quality` runs the native Ruff, mypy, basedpyright, pytest,
coverage.py, package, audit, and mutmut checks. `pyproject.toml` is their source of
truth. `quality-policy.lock.json` records the exact native tool configuration so
that changes to exclusions, severities, thresholds, test discovery, and task
commands appear as explicit policy changes. Its SHA-256 is pinned in
`scripts/check_quality_policy.py`; a config change requires updating both the
readable snapshot and the digest for review.

The `audit` task runs pip-audit in strict mode on the locked export of every
dependency group and extra. When `AUDIT_BASE` names a commit, as CI sets it for
pull requests and the merge queue, the task also audits that commit's lock with
the same pip-audit and fails only on vulnerabilities absent there. Findings
match by package and any shared advisory ID or alias, not by version; inherited
findings print as warnings. Unaudited dependencies and other strict failures
still fail, and a base that cannot be audited fails on every finding. Neither
pip-audit nor `uv audit` (uv 0.12.17) can compare against a base commit; their
`--ignore-vuln` and `--ignore` options skip an ID at every version, so a static
allowlist would need an edit for each new advisory. GitHub's
`dependency-review-action` fails only on runtime scope by default, while this
audit covers development groups and extras. Its `allow-ghsas` skips an advisory
at every version, and it reads GitHub's advisory database rather than the
PyPI/OSV data the full audit uses, so pull request and release results could
disagree. It also needs explicit refs for `merge_group` and does not run
locally. `scripts/compare_dependency_audits.py` therefore compares pip-audit's
JSON reports. Local, push, and release runs leave `AUDIT_BASE` empty and fail on
any advisory. Scheduled full audits with alerts are tracked in
[VOL-2028](https://konghq.atlassian.net/browse/VOL-2028).

The small policy check handles relationships native tools do not express:
every Git-tracked handwritten `.py` and `.pyi` file must appear in
[Ruff's own file inventory](https://docs.astral.sh/ruff/configuration/), tool
configuration cannot be nested, and suppressions must match the exact reviewed
record in `quality-exceptions.json`. Unchecked type decorators and unrecorded type suppressions are forbidden. Generated
OpenAPI files are checked by regeneration in the required `generated` task.
Runtime coverage uses
[coverage.py `source_dirs`](https://coverage.readthedocs.io/en/latest/source.html)
so unimported modules count toward the 100% line and branch threshold.

Diagnostic fixtures deliberately call public APIs with invalid types. Their
exact mypy and basedpyright expected-error comments are limited to named files.
Both native checkers reject an expectation when its diagnostic disappears.
One internal `DynamicCallback` alias retains the public generic `Channel.on`
contract with a line-scoped mypy `explicit-any` exception. The policy verifies
its exact declaration; changing its scope or leaving it unused fails.
Ruff's `RUF100` rejects unused Ruff suppressions. The reviewed `S603` exception
is pinned to one function; six `S404` records cover exact shell-free subprocess
imports. These directives must remain used, and call-site security rules stay active. Basedpyright's
[native configuration](https://docs.basedpyright.com/latest/configuration/config-files/)
remains independently active; this policy lock does not replace type checking.

The lock is a review signal, not a second lint implementation. It must be
updated only for an intentional policy change, with the native tool
configuration and the lock diff reviewed together.
