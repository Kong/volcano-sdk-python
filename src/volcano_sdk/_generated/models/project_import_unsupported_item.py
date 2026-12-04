from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_import_resource_kind import check_project_import_resource_kind
from ..models.project_import_resource_kind import ProjectImportResourceKind
from typing import cast






T = TypeVar("T", bound="ProjectImportUnsupportedItem")



@_attrs_define
class ProjectImportUnsupportedItem:
    """ 
        Attributes:
            kind (ProjectImportResourceKind):
            name (str):
            path (str): Repository-relative path of the item.
            reason (str):
     """

    kind: ProjectImportResourceKind
    name: str
    path: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        name = self.name

        path = self.path

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "name": name,
            "path": path,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_project_import_resource_kind(d.pop("kind"))




        name = d.pop("name")

        path = d.pop("path")

        reason = d.pop("reason")

        project_import_unsupported_item = cls(
            kind=kind,
            name=name,
            path=path,
            reason=reason,
        )


        project_import_unsupported_item.additional_properties = d
        return project_import_unsupported_item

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
