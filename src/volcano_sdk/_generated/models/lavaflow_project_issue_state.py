from typing import Literal

LavaflowProjectIssueState = Literal['awaiting_pickup', 'cancelled', 'diagnosis_complete', 'failed', 'fix_merged', 'fix_unavailable', 'fixing', 'ignored', 'investigating', 'merge_queued', 'needs_review', 'pull_request_closed', 'queued', 'resolved', 'reviewing', 'waiting_for_approval', 'waiting_for_checks']

LAVAFLOW_PROJECT_ISSUE_STATE_VALUES: set[LavaflowProjectIssueState] = { 'awaiting_pickup', 'cancelled', 'diagnosis_complete', 'failed', 'fix_merged', 'fix_unavailable', 'fixing', 'ignored', 'investigating', 'merge_queued', 'needs_review', 'pull_request_closed', 'queued', 'resolved', 'reviewing', 'waiting_for_approval', 'waiting_for_checks',  }

def check_lavaflow_project_issue_state(value: str) -> LavaflowProjectIssueState:
    if value in LAVAFLOW_PROJECT_ISSUE_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LAVAFLOW_PROJECT_ISSUE_STATE_VALUES!r}")
