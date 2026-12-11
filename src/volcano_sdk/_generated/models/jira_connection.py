from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID






T = TypeVar("T", bound="JiraConnection")



@_attrs_define
class JiraConnection:
    """ 
        Attributes:
            id (UUID):
            connector_id (UUID):
            display_name (str):
            site_name (str):
     """

    id: UUID
    connector_id: UUID
    display_name: str
    site_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        connector_id = str(self.connector_id)

        display_name = self.display_name

        site_name = self.site_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "connector_id": connector_id,
            "display_name": display_name,
            "site_name": site_name,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        connector_id = UUID(d.pop("connector_id"))




        display_name = d.pop("display_name")

        site_name = d.pop("site_name")

        jira_connection = cls(
            id=id,
            connector_id=connector_id,
            display_name=display_name,
            site_name=site_name,
        )


        jira_connection.additional_properties = d
        return jira_connection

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
