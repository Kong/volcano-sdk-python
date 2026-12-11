from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="LavaflowRunCreate")



@_attrs_define
class LavaflowRunCreate:
    """ The project, and the issue to start a run on.

        Attributes:
            project_id (UUID): The project the issue belongs to.
            issue_id (UUID): The issue to start a run on.
            after_run_id (UUID | Unset): The preceding run on a written issue. If a later run already exists, return that
                run.
     """

    project_id: UUID
    issue_id: UUID
    after_run_id: UUID | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        project_id = str(self.project_id)

        issue_id = str(self.issue_id)

        after_run_id: str | Unset = UNSET
        if not isinstance(self.after_run_id, Unset):
            after_run_id = str(self.after_run_id)


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "project_id": project_id,
            "issue_id": issue_id,
        })
        if after_run_id is not UNSET:
            field_dict["after_run_id"] = after_run_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        project_id = UUID(d.pop("project_id"))




        issue_id = UUID(d.pop("issue_id"))




        _after_run_id = d.pop("after_run_id", UNSET)
        after_run_id: UUID | Unset
        if isinstance(_after_run_id,  Unset):
            after_run_id = UNSET
        else:
            after_run_id = UUID(_after_run_id)




        lavaflow_run_create = cls(
            project_id=project_id,
            issue_id=issue_id,
            after_run_id=after_run_id,
        )

        return lavaflow_run_create

