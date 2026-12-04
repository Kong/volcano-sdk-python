from typing import Literal

LavaflowIssuePromptCreateMode = Literal['follow_up']

LAVAFLOW_ISSUE_PROMPT_CREATE_MODE_VALUES: set[LavaflowIssuePromptCreateMode] = { 'follow_up',  }

def check_lavaflow_issue_prompt_create_mode(value: str) -> LavaflowIssuePromptCreateMode:
    if value in LAVAFLOW_ISSUE_PROMPT_CREATE_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LAVAFLOW_ISSUE_PROMPT_CREATE_MODE_VALUES!r}")
