from typing import Literal

ProjectImportRootCandidateReason = Literal['nextjs_app', 'volcano_functions']

PROJECT_IMPORT_ROOT_CANDIDATE_REASON_VALUES: set[ProjectImportRootCandidateReason] = { 'nextjs_app', 'volcano_functions',  }

def check_project_import_root_candidate_reason(value: str) -> ProjectImportRootCandidateReason:
    if value in PROJECT_IMPORT_ROOT_CANDIDATE_REASON_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_IMPORT_ROOT_CANDIDATE_REASON_VALUES!r}")
