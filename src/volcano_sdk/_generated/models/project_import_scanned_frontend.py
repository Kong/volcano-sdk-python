from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ProjectImportScannedFrontend")



@_attrs_define
class ProjectImportScannedFrontend:
    """ 
        Attributes:
            name (str):
            workspace (str): The frontend's workspace relative to the root directory; empty for the root directory itself.
            app_root (str): The app relative to its workspace; empty for the workspace itself.
            framework (str): `nextjs`, another framework its package names (such as `vite` or `astro`), or `unknown`.
            supported (bool):
     """

    name: str
    workspace: str
    app_root: str
    framework: str
    supported: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        workspace = self.workspace

        app_root = self.app_root

        framework = self.framework

        supported = self.supported


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "workspace": workspace,
            "app_root": app_root,
            "framework": framework,
            "supported": supported,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        workspace = d.pop("workspace")

        app_root = d.pop("app_root")

        framework = d.pop("framework")

        supported = d.pop("supported")

        project_import_scanned_frontend = cls(
            name=name,
            workspace=workspace,
            app_root=app_root,
            framework=framework,
            supported=supported,
        )


        project_import_scanned_frontend.additional_properties = d
        return project_import_scanned_frontend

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
