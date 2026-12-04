from typing import Literal

ProjectImportScannedFunctionKind = Literal['durable', 'standard']

PROJECT_IMPORT_SCANNED_FUNCTION_KIND_VALUES: set[ProjectImportScannedFunctionKind] = { 'durable', 'standard',  }

def check_project_import_scanned_function_kind(value: str) -> ProjectImportScannedFunctionKind:
    if value in PROJECT_IMPORT_SCANNED_FUNCTION_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_IMPORT_SCANNED_FUNCTION_KIND_VALUES!r}")
