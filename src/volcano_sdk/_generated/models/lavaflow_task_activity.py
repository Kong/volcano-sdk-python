from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="LavaflowTaskActivity")



@_attrs_define
class LavaflowTaskActivity:
    """ 
        Attributes:
            sequence (int):
            occurred_at (datetime.datetime):
            actor (str):
            message (str):
            run_id (UUID):
     """

    sequence: int
    occurred_at: datetime.datetime
    actor: str
    message: str
    run_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        sequence = self.sequence

        occurred_at = self.occurred_at.isoformat()

        actor = self.actor

        message = self.message

        run_id = str(self.run_id)


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sequence": sequence,
            "occurred_at": occurred_at,
            "actor": actor,
            "message": message,
            "run_id": run_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sequence = d.pop("sequence")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))




        actor = d.pop("actor")

        message = d.pop("message")

        run_id = UUID(d.pop("run_id"))




        lavaflow_task_activity = cls(
            sequence=sequence,
            occurred_at=occurred_at,
            actor=actor,
            message=message,
            run_id=run_id,
        )


        lavaflow_task_activity.additional_properties = d
        return lavaflow_task_activity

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
