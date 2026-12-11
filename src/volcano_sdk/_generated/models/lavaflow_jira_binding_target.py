from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID






T = TypeVar("T", bound="LavaflowJiraBindingTarget")



@_attrs_define
class LavaflowJiraBindingTarget:
    """ 
        Attributes:
            approval_id (UUID): A binding pairing verified by an administrator in Jira.
     """

    approval_id: UUID





    def to_dict(self) -> dict[str, Any]:
        approval_id = str(self.approval_id)


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "approval_id": approval_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        approval_id = UUID(d.pop("approval_id"))




        lavaflow_jira_binding_target = cls(
            approval_id=approval_id,
        )

        return lavaflow_jira_binding_target

