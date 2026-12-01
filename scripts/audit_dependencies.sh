#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

# Audit the lock, including development tools and optional runtime dependencies.
# Exclude only this project's editable entry, which has no upstream advisory record.
export_requirements() {
  uv export --locked --all-groups --all-extras --no-emit-project --format requirements-txt
}

audit_requirements() {
  uv run --frozen --no-sync python -I -m pip_audit \
    --strict --disable-pip --require-hashes --progress-spinner off --requirement /dev/stdin "$@"
}

if [[ -z "${AUDIT_BASE:-}" ]]; then
  export_requirements | audit_requirements
  exit
fi

# With AUDIT_BASE, fail only on known vulnerabilities the base commit's lock lacks.
# Any other audit failure, including an unaudited dependency, still fails.
work="$(mktemp -d)"
cleanup() {
  if [[ -d "$work/base" ]]; then
    git worktree remove --force "$work/base" || true
  fi
  rm -rf "$work"
}
trap cleanup EXIT

audit_json() {
  audit_requirements --format json --aliases on --desc off --output "$1"
}

export_requirements > "$work/head.txt"
head_status=0
audit_json "$work/head.json" < "$work/head.txt" || head_status=$?
if [[ $head_status -ne 1 || ! -s "$work/head.json" ]]; then
  exit "$head_status"
fi

# Materialize the base tree only to export its lock; audit it with the head's tools.
base_status=1
if git worktree add --quiet --detach "$work/base" "$AUDIT_BASE" &&
  (cd "$work/base" && export_requirements) > "$work/base.txt"; then
  base_status=0
  audit_json "$work/base.json" < "$work/base.txt" || base_status=$?
fi
if [[ $base_status -gt 1 ]]; then
  rm -f "$work/base.json"
fi
uv run --frozen --no-sync python -I scripts/compare_dependency_audits.py \
  "$work/head.json" "$work/base.json"
