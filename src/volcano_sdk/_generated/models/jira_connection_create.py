from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID






T = TypeVar("T", bound="JiraConnectionCreate")



@_attrs_define
class JiraConnectionCreate:
    """ 
        Attributes:
            pairing_id (UUID):
     """

    pairing_id: UUID





    def to_dict(self) -> dict[str, Any]:
        pairing_id = str(self.pairing_id)


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "pairing_id": pairing_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pairing_id = UUID(d.pop("pairing_id"))




        jira_connection_create = cls(
            pairing_id=pairing_id,
        )

        return jira_connection_create

