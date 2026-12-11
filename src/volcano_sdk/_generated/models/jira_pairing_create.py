from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.jira_pairing_create_purpose import check_jira_pairing_create_purpose
from ..models.jira_pairing_create_purpose import JiraPairingCreatePurpose
from typing import cast






T = TypeVar("T", bound="JiraPairingCreate")



@_attrs_define
class JiraPairingCreate:
    """ 
        Attributes:
            purpose (JiraPairingCreatePurpose):
     """

    purpose: JiraPairingCreatePurpose





    def to_dict(self) -> dict[str, Any]:
        purpose: str = self.purpose


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "purpose": purpose,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        purpose = check_jira_pairing_create_purpose(d.pop("purpose"))




        jira_pairing_create = cls(
            purpose=purpose,
        )

        return jira_pairing_create

