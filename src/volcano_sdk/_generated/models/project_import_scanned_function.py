from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_import_scanned_function_kind import check_project_import_scanned_function_kind
from ..models.project_import_scanned_function_kind import ProjectImportScannedFunctionKind
from typing import cast






T = TypeVar("T", bound="ProjectImportScannedFunction")



@_attrs_define
class ProjectImportScannedFunction:
    """ 
        Attributes:
            name (str):
            runtime (str):
            kind (ProjectImportScannedFunctionKind):
     """

    name: str
    runtime: str
    kind: ProjectImportScannedFunctionKind
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        runtime = self.runtime

        kind: str = self.kind


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "runtime": runtime,
            "kind": kind,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        runtime = d.pop("runtime")

        kind = check_project_import_scanned_function_kind(d.pop("kind"))




        project_import_scanned_function = cls(
            name=name,
            runtime=runtime,
            kind=kind,
        )


        project_import_scanned_function.additional_properties = d
        return project_import_scanned_function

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
