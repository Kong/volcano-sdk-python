from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.lavaflow_issue_prompt_create_mode import check_lavaflow_issue_prompt_create_mode
from ..models.lavaflow_issue_prompt_create_mode import LavaflowIssuePromptCreateMode
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="LavaflowIssuePromptCreate")



@_attrs_define
class LavaflowIssuePromptCreate:
    """ 
        Attributes:
            project_id (UUID):
            issue_id (UUID):
            expected_version (int):
            mode (LavaflowIssuePromptCreateMode):
            description (str):
     """

    project_id: UUID
    issue_id: UUID
    expected_version: int
    mode: LavaflowIssuePromptCreateMode
    description: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        project_id = str(self.project_id)

        issue_id = str(self.issue_id)

        expected_version = self.expected_version

        mode: str = self.mode

        description = self.description


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "project_id": project_id,
            "issue_id": issue_id,
            "expected_version": expected_version,
            "mode": mode,
            "description": description,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        project_id = UUID(d.pop("project_id"))




        issue_id = UUID(d.pop("issue_id"))




        expected_version = d.pop("expected_version")

        mode = check_lavaflow_issue_prompt_create_mode(d.pop("mode"))




        description = d.pop("description")

        lavaflow_issue_prompt_create = cls(
            project_id=project_id,
            issue_id=issue_id,
            expected_version=expected_version,
            mode=mode,
            description=description,
        )


        lavaflow_issue_prompt_create.additional_properties = d
        return lavaflow_issue_prompt_create

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
