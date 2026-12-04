from typing import Literal

LavaflowIssuePromptMode = Literal['follow_up', 'original', 'replace']

LAVAFLOW_ISSUE_PROMPT_MODE_VALUES: set[LavaflowIssuePromptMode] = { 'follow_up', 'original', 'replace',  }

def check_lavaflow_issue_prompt_mode(value: str) -> LavaflowIssuePromptMode:
    if value in LAVAFLOW_ISSUE_PROMPT_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LAVAFLOW_ISSUE_PROMPT_MODE_VALUES!r}")
