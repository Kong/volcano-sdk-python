from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.import_provider import check_import_provider
from ..models.import_provider import ImportProvider
from ..models.project_import_run_status import check_project_import_run_status
from ..models.project_import_run_status import ProjectImportRunStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.deployment_reference import DeploymentReference
  from ..models.git_deployment_migration_failure import GitDeploymentMigrationFailure
  from ..models.resource_reference import ResourceReference





T = TypeVar("T", bound="ProjectImportRun")



@_attrs_define
class ProjectImportRun:
    """ 
        Attributes:
            id (str):
            provider (ImportProvider): Where an import comes from. `vercel` imports a Vercel project through a Vercel
                Integration connection. `github` imports a GitHub repository through the caller's own GitHub connection (`GET
                /user/git/connections`) and one of its Volcano GitHub App installations; it has no connect flow of its own under
                `/user/imports`.
            source_id (str):
            destination_project_name (str):
            resource (ResourceReference): Stable reference to a Volcano resource.
            deployment (DeploymentReference): Stable reference to a Volcano deployment run.
            status (ProjectImportRunStatus):
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            error_code (str | Unset): Set when `status` is `failed`: `import.deployment_skipped` when the import's
                deployment was skipped, otherwise the error code of the Git deployment run the import started (see
                `GitDeploymentRunError.code`), such as `migration_failed`, `migration_invalid_layout`, `migration_timeout`,
                `source_invalid`, `deploy_refused`, `child_deploy_failed`, `child_deploy_not_started`, or `deploy_failed`. Treat
                a code you do not know as a failure.
            error_message (str | Unset):
            migration_failure (GitDeploymentMigrationFailure | Unset): The migration run that failed a deployment run, and
                the file whose SQL failed when one did. A Git deployment run or an import run carries it when its error code is
                `migration_failed` and a migration run it started failed. When migration runs on several databases failed, the
                first by database name. Nothing from the push deployed. Fix the file and push again: the next run applies only
                the files the database's history does not record.
     """

    id: str
    provider: ImportProvider
    source_id: str
    destination_project_name: str
    resource: ResourceReference
    deployment: DeploymentReference
    status: ProjectImportRunStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    error_code: str | Unset = UNSET
    error_message: str | Unset = UNSET
    migration_failure: GitDeploymentMigrationFailure | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.deployment_reference import DeploymentReference # noqa: PLC0415
        from ..models.git_deployment_migration_failure import GitDeploymentMigrationFailure # noqa: PLC0415
        from ..models.resource_reference import ResourceReference # noqa: PLC0415
        id = self.id

        provider: str = self.provider

        source_id = self.source_id

        destination_project_name = self.destination_project_name

        resource = self.resource.to_dict()

        deployment = self.deployment.to_dict()

        status: str = self.status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        error_code = self.error_code

        error_message = self.error_message

        migration_failure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.migration_failure, Unset):
            migration_failure = self.migration_failure.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "provider": provider,
            "source_id": source_id,
            "destination_project_name": destination_project_name,
            "resource": resource,
            "deployment": deployment,
            "status": status,
            "created_at": created_at,
            "updated_at": updated_at,
        })
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if error_message is not UNSET:
            field_dict["error_message"] = error_message
        if migration_failure is not UNSET:
            field_dict["migration_failure"] = migration_failure

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deployment_reference import DeploymentReference # noqa: PLC0415
        from ..models.git_deployment_migration_failure import GitDeploymentMigrationFailure # noqa: PLC0415
        from ..models.resource_reference import ResourceReference # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        provider = check_import_provider(d.pop("provider"))




        source_id = d.pop("source_id")

        destination_project_name = d.pop("destination_project_name")

        resource = ResourceReference.from_dict(d.pop("resource"))




        deployment = DeploymentReference.from_dict(d.pop("deployment"))




        status = check_project_import_run_status(d.pop("status"))




        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))




        error_code = d.pop("error_code", UNSET)

        error_message = d.pop("error_message", UNSET)

        _migration_failure = d.pop("migration_failure", UNSET)
        migration_failure: GitDeploymentMigrationFailure | Unset
        if isinstance(_migration_failure,  Unset):
            migration_failure = UNSET
        else:
            migration_failure = GitDeploymentMigrationFailure.from_dict(_migration_failure)




        project_import_run = cls(
            id=id,
            provider=provider,
            source_id=source_id,
            destination_project_name=destination_project_name,
            resource=resource,
            deployment=deployment,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            error_code=error_code,
            error_message=error_message,
            migration_failure=migration_failure,
        )


        project_import_run.additional_properties = d
        return project_import_run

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
