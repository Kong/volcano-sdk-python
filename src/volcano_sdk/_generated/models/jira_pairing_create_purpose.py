from typing import Literal

JiraPairingCreatePurpose = Literal['binding', 'identity']

JIRA_PAIRING_CREATE_PURPOSE_VALUES: set[JiraPairingCreatePurpose] = { 'binding', 'identity',  }

def check_jira_pairing_create_purpose(value: str) -> JiraPairingCreatePurpose:
    if value in JIRA_PAIRING_CREATE_PURPOSE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {JIRA_PAIRING_CREATE_PURPOSE_VALUES!r}")
