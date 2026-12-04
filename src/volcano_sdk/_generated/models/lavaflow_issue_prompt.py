from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.lavaflow_issue_prompt_mode import check_lavaflow_issue_prompt_mode
from ..models.lavaflow_issue_prompt_mode import LavaflowIssuePromptMode
from ..models.lavaflow_issue_prompt_status import check_lavaflow_issue_prompt_status
from ..models.lavaflow_issue_prompt_status import LavaflowIssuePromptStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="LavaflowIssuePrompt")



@_attrs_define
class LavaflowIssuePrompt:
    """ 
        Attributes:
            version (int):
            mode (LavaflowIssuePromptMode):
            description (str):
            created_at (datetime.datetime):
            status (LavaflowIssuePromptStatus):
            author (str | Unset):
            redacted (bool | Unset):
            applied_at (datetime.datetime | Unset):
            run_id (UUID | Unset):
     """

    version: int
    mode: LavaflowIssuePromptMode
    description: str
    created_at: datetime.datetime
    status: LavaflowIssuePromptStatus
    author: str | Unset = UNSET
    redacted: bool | Unset = UNSET
    applied_at: datetime.datetime | Unset = UNSET
    run_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        version = self.version

        mode: str = self.mode

        description = self.description

        created_at = self.created_at.isoformat()

        status: str = self.status

        author = self.author

        redacted = self.redacted

        applied_at: str | Unset = UNSET
        if not isinstance(self.applied_at, Unset):
            applied_at = self.applied_at.isoformat()

        run_id: str | Unset = UNSET
        if not isinstance(self.run_id, Unset):
            run_id = str(self.run_id)


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "version": version,
            "mode": mode,
            "description": description,
            "created_at": created_at,
            "status": status,
        })
        if author is not UNSET:
            field_dict["author"] = author
        if redacted is not UNSET:
            field_dict["redacted"] = redacted
        if applied_at is not UNSET:
            field_dict["applied_at"] = applied_at
        if run_id is not UNSET:
            field_dict["run_id"] = run_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = d.pop("version")

        mode = check_lavaflow_issue_prompt_mode(d.pop("mode"))




        description = d.pop("description")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        status = check_lavaflow_issue_prompt_status(d.pop("status"))




        author = d.pop("author", UNSET)

        redacted = d.pop("redacted", UNSET)

        _applied_at = d.pop("applied_at", UNSET)
        applied_at: datetime.datetime | Unset
        if isinstance(_applied_at,  Unset):
            applied_at = UNSET
        else:
            applied_at = datetime.datetime.fromisoformat(_applied_at)




        _run_id = d.pop("run_id", UNSET)
        run_id: UUID | Unset
        if isinstance(_run_id,  Unset):
            run_id = UNSET
        else:
            run_id = UUID(_run_id)




        lavaflow_issue_prompt = cls(
            version=version,
            mode=mode,
            description=description,
            created_at=created_at,
            status=status,
            author=author,
            redacted=redacted,
            applied_at=applied_at,
            run_id=run_id,
        )


        lavaflow_issue_prompt.additional_properties = d
        return lavaflow_issue_prompt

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
