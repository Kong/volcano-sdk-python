from typing import Literal

ListLavaflowIssuesView = Literal['archived', 'current', 'recent_finished']

LIST_LAVAFLOW_ISSUES_VIEW_VALUES: set[ListLavaflowIssuesView] = { 'archived', 'current', 'recent_finished',  }

def check_list_lavaflow_issues_view(value: str) -> ListLavaflowIssuesView:
    if value in LIST_LAVAFLOW_ISSUES_VIEW_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_LAVAFLOW_ISSUES_VIEW_VALUES!r}")
