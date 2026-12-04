from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_import_target import check_project_import_target
from ..models.project_import_target import ProjectImportTarget
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ProjectImportPreflightRequest")



@_attrs_define
class ProjectImportPreflightRequest:
    """ 
        Attributes:
            connection_id (UUID):
            source_id (str):
            project_name (str):
            target (ProjectImportTarget):
            confirm_environment_variable_read (bool | Unset): Set to true only after the user confirms an immediately
                preceding disclosure that the Vercel Integration grant permits reads and writes, while this preflight reads
                production variable values only. When false or omitted, preflight reads variable metadata only and reports
                readable values as manual input. `github` reads no variable values and ignores it. Default: False.
            branch (str | Unset): `github` only. The branch to deploy, which becomes the project's production branch. Omit
                it to use the repository's default branch.
            root_directory (str | Unset): `github` only. The repository directory, relative to its root, that holds the
                project, as in a monorepo. Omit it or send an empty string for the repository root. It becomes the project's
                root directory. A deployment receives only this directory.
            app_root (str | Unset): `github` only. The directory of the Next.js app, relative to `root_directory`, when the
                root directory holds a workspace that installs the app, as in a pnpm, npm or Yarn monorepo. Omit it or send an
                empty string for the app at the root directory. It becomes the project's frontend app root. A repository whose
                `.volcano/source-layout.json` names its frontends takes none, and sending one is refused with
                `import_source_invalid`.
     """

    connection_id: UUID
    source_id: str
    project_name: str
    target: ProjectImportTarget
    confirm_environment_variable_read: bool | Unset = False
    branch: str | Unset = UNSET
    root_directory: str | Unset = UNSET
    app_root: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        connection_id = str(self.connection_id)

        source_id = self.source_id

        project_name = self.project_name

        target: str = self.target

        confirm_environment_variable_read = self.confirm_environment_variable_read

        branch = self.branch

        root_directory = self.root_directory

        app_root = self.app_root


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "connection_id": connection_id,
            "source_id": source_id,
            "project_name": project_name,
            "target": target,
        })
        if confirm_environment_variable_read is not UNSET:
            field_dict["confirm_environment_variable_read"] = confirm_environment_variable_read
        if branch is not UNSET:
            field_dict["branch"] = branch
        if root_directory is not UNSET:
            field_dict["root_directory"] = root_directory
        if app_root is not UNSET:
            field_dict["app_root"] = app_root

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection_id = UUID(d.pop("connection_id"))




        source_id = d.pop("source_id")

        project_name = d.pop("project_name")

        target = check_project_import_target(d.pop("target"))




        confirm_environment_variable_read = d.pop("confirm_environment_variable_read", UNSET)

        branch = d.pop("branch", UNSET)

        root_directory = d.pop("root_directory", UNSET)

        app_root = d.pop("app_root", UNSET)

        project_import_preflight_request = cls(
            connection_id=connection_id,
            source_id=source_id,
            project_name=project_name,
            target=target,
            confirm_environment_variable_read=confirm_environment_variable_read,
            branch=branch,
            root_directory=root_directory,
            app_root=app_root,
        )


        project_import_preflight_request.additional_properties = d
        return project_import_preflight_request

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
