from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="LavaflowJiraBinding")



@_attrs_define
class LavaflowJiraBinding:
    """ The Jira project whose mentions reach the bound Volcano project.

        Attributes:
            project_id (str): Jira’s numeric project ID.
            project_key (str):
            site_name (str | Unset): The Jira site's hostname.
     """

    project_id: str
    project_key: str
    site_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        project_id = self.project_id

        project_key = self.project_key

        site_name = self.site_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "project_id": project_id,
            "project_key": project_key,
        })
        if site_name is not UNSET:
            field_dict["site_name"] = site_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        project_id = d.pop("project_id")

        project_key = d.pop("project_key")

        site_name = d.pop("site_name", UNSET)

        lavaflow_jira_binding = cls(
            project_id=project_id,
            project_key=project_key,
            site_name=site_name,
        )


        lavaflow_jira_binding.additional_properties = d
        return lavaflow_jira_binding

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
