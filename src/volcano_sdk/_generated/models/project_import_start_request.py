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

if TYPE_CHECKING:
  from ..models.project_import_variable import ProjectImportVariable





T = TypeVar("T", bound="ProjectImportStartRequest")



@_attrs_define
class ProjectImportStartRequest:
    """ 
        Attributes:
            connection_id (UUID):
            source_id (str):
            project_name (str):
            target (ProjectImportTarget):
            preflight_fingerprint (str):
            confirm_environment_variable_read (bool | Unset): Required by `vercel`, which reads production variable values.
                `github` reads none and does not need it.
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
            deploy_migrations (bool | Unset): `github` only. Turns on applying `volcano/migrations`, or
                `supabase/migrations` when `volcano/migrations` holds no SQL files, for later pushes. The first deployment never
                applies migrations, because a new project has no database yet; preflight reports the files it found. Turning it
                on while database migrations are unavailable is refused with `feature_unavailable`. Default: False.
            variables (list[ProjectImportVariable] | Unset): `github` only. Project variables to store before the first
                deployment. Nothing is read from the repository's env files. A name must start with a letter or underscore and
                hold only letters, digits and underscores, must not be reserved, and must not repeat another entry's; otherwise
                the start is refused with 400 `import_variable_name_invalid`. The whole request body is limited to 1 MiB; a
                larger one is refused with 413.
     """

    connection_id: UUID
    source_id: str
    project_name: str
    target: ProjectImportTarget
    preflight_fingerprint: str
    confirm_environment_variable_read: bool | Unset = UNSET
    branch: str | Unset = UNSET
    root_directory: str | Unset = UNSET
    app_root: str | Unset = UNSET
    deploy_migrations: bool | Unset = False
    variables: list[ProjectImportVariable] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.project_import_variable import ProjectImportVariable # noqa: PLC0415
        connection_id = str(self.connection_id)

        source_id = self.source_id

        project_name = self.project_name

        target: str = self.target

        preflight_fingerprint = self.preflight_fingerprint

        confirm_environment_variable_read = self.confirm_environment_variable_read

        branch = self.branch

        root_directory = self.root_directory

        app_root = self.app_root

        deploy_migrations = self.deploy_migrations

        variables: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.variables, Unset):
            variables = []
            for variables_item_data in self.variables:
                variables_item = variables_item_data.to_dict()
                variables.append(variables_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "connection_id": connection_id,
            "source_id": source_id,
            "project_name": project_name,
            "target": target,
            "preflight_fingerprint": preflight_fingerprint,
        })
        if confirm_environment_variable_read is not UNSET:
            field_dict["confirm_environment_variable_read"] = confirm_environment_variable_read
        if branch is not UNSET:
            field_dict["branch"] = branch
        if root_directory is not UNSET:
            field_dict["root_directory"] = root_directory
        if app_root is not UNSET:
            field_dict["app_root"] = app_root
        if deploy_migrations is not UNSET:
            field_dict["deploy_migrations"] = deploy_migrations
        if variables is not UNSET:
            field_dict["variables"] = variables

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_import_variable import ProjectImportVariable # noqa: PLC0415
        d = dict(src_dict)
        connection_id = UUID(d.pop("connection_id"))




        source_id = d.pop("source_id")

        project_name = d.pop("project_name")

        target = check_project_import_target(d.pop("target"))




        preflight_fingerprint = d.pop("preflight_fingerprint")

        confirm_environment_variable_read = d.pop("confirm_environment_variable_read", UNSET)

        branch = d.pop("branch", UNSET)

        root_directory = d.pop("root_directory", UNSET)

        app_root = d.pop("app_root", UNSET)

        deploy_migrations = d.pop("deploy_migrations", UNSET)

        _variables = d.pop("variables", UNSET)
        variables: list[ProjectImportVariable] | Unset = UNSET
        if _variables is not UNSET:
            variables = []
            for variables_item_data in _variables:
                variables_item = ProjectImportVariable.from_dict(variables_item_data)



                variables.append(variables_item)


        project_import_start_request = cls(
            connection_id=connection_id,
            source_id=source_id,
            project_name=project_name,
            target=target,
            preflight_fingerprint=preflight_fingerprint,
            confirm_environment_variable_read=confirm_environment_variable_read,
            branch=branch,
            root_directory=root_directory,
            app_root=app_root,
            deploy_migrations=deploy_migrations,
            variables=variables,
        )


        project_import_start_request.additional_properties = d
        return project_import_start_request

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
