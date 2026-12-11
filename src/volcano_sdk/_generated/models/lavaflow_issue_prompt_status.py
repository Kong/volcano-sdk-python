from typing import Literal

LavaflowIssuePromptStatus = Literal['applied', 'failed', 'queued', 'saved', 'superseded']

LAVAFLOW_ISSUE_PROMPT_STATUS_VALUES: set[LavaflowIssuePromptStatus] = { 'applied', 'failed', 'queued', 'saved', 'superseded',  }

def check_lavaflow_issue_prompt_status(value: str) -> LavaflowIssuePromptStatus:
    if value in LAVAFLOW_ISSUE_PROMPT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LAVAFLOW_ISSUE_PROMPT_STATUS_VALUES!r}")
