from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.frontend_deployment_deploy_source import check_frontend_deployment_deploy_source
from ..models.frontend_deployment_deploy_source import FrontendDeploymentDeploySource
from ..models.frontend_deployment_operation import check_frontend_deployment_operation
from ..models.frontend_deployment_operation import FrontendDeploymentOperation
from ..models.frontend_deployment_status import check_frontend_deployment_status
from ..models.frontend_deployment_status import FrontendDeploymentStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.deployment_commit import DeploymentCommit
  from ..models.deployment_progress import DeploymentProgress





T = TypeVar("T", bound="FrontendDeployment")



@_attrs_define
class FrontendDeployment:
    """ 
        Attributes:
            id (UUID):
            frontend_id (UUID):
            project_id (UUID):
            operation (FrontendDeploymentOperation):
            status (FrontendDeploymentStatus): Deployment lifecycle status. A `degraded` redeploy remains available while
                edge-only recovery is retried. A `failed` redeploy is recorded here while the
                frontend keeps serving its previous deployment.
            deploy_source (FrontendDeploymentDeploySource): What initiated this deployment.
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            initiated_by (str | Unset): Platform user that triggered a request-initiated deployment; absent for git and
                system deployments.
            commit (DeploymentCommit | Unset): The commit the deployment's source came from: the commit a deploy client
                reported, or for a deployment a Git deployment run made, the commit the run deployed. Absent when there is
                neither. A frontend deployment that publishes another deployment's build carries the commit that deployment's
                client reported; one that publishes a Git deployment run's build has none.
            git_deployment_run_id (UUID | Unset): The Git deployment run that made this deployment. Absent for a deployment
                no Git deployment run made.
            source_deployment_id (UUID | Unset): The deployment whose build this deployment published instead of compiling
                its own source. Absent when the deployment compiled.
            site_url (str | Unset):
            build_duration_seconds (int | Unset): Total build time recorded for this deployment, in seconds.
            build_count (int | Unset): Number of completed builds included in build_duration_seconds.
            build_duration_recorded_at (datetime.datetime | Unset): When the build time was last recorded.
            progress (DeploymentProgress | Unset): Normalized live progress derived from the deployment workflow and build
                phases.
            error_message (str | Unset):
     """

    id: UUID
    frontend_id: UUID
    project_id: UUID
    operation: FrontendDeploymentOperation
    status: FrontendDeploymentStatus
    deploy_source: FrontendDeploymentDeploySource
    created_at: datetime.datetime
    updated_at: datetime.datetime
    initiated_by: str | Unset = UNSET
    commit: DeploymentCommit | Unset = UNSET
    git_deployment_run_id: UUID | Unset = UNSET
    source_deployment_id: UUID | Unset = UNSET
    site_url: str | Unset = UNSET
    build_duration_seconds: int | Unset = UNSET
    build_count: int | Unset = UNSET
    build_duration_recorded_at: datetime.datetime | Unset = UNSET
    progress: DeploymentProgress | Unset = UNSET
    error_message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.deployment_commit import DeploymentCommit # noqa: PLC0415
        from ..models.deployment_progress import DeploymentProgress # noqa: PLC0415
        id = str(self.id)

        frontend_id = str(self.frontend_id)

        project_id = str(self.project_id)

        operation: str = self.operation

        status: str = self.status

        deploy_source: str = self.deploy_source

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        initiated_by = self.initiated_by

        commit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.commit, Unset):
            commit = self.commit.to_dict()

        git_deployment_run_id: str | Unset = UNSET
        if not isinstance(self.git_deployment_run_id, Unset):
            git_deployment_run_id = str(self.git_deployment_run_id)

        source_deployment_id: str | Unset = UNSET
        if not isinstance(self.source_deployment_id, Unset):
            source_deployment_id = str(self.source_deployment_id)

        site_url = self.site_url

        build_duration_seconds = self.build_duration_seconds

        build_count = self.build_count

        build_duration_recorded_at: str | Unset = UNSET
        if not isinstance(self.build_duration_recorded_at, Unset):
            build_duration_recorded_at = self.build_duration_recorded_at.isoformat()

        progress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.progress, Unset):
            progress = self.progress.to_dict()

        error_message = self.error_message


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "frontend_id": frontend_id,
            "project_id": project_id,
            "operation": operation,
            "status": status,
            "deploy_source": deploy_source,
            "created_at": created_at,
            "updated_at": updated_at,
        })
        if initiated_by is not UNSET:
            field_dict["initiated_by"] = initiated_by
        if commit is not UNSET:
            field_dict["commit"] = commit
        if git_deployment_run_id is not UNSET:
            field_dict["git_deployment_run_id"] = git_deployment_run_id
        if source_deployment_id is not UNSET:
            field_dict["source_deployment_id"] = source_deployment_id
        if site_url is not UNSET:
            field_dict["site_url"] = site_url
        if build_duration_seconds is not UNSET:
            field_dict["build_duration_seconds"] = build_duration_seconds
        if build_count is not UNSET:
            field_dict["build_count"] = build_count
        if build_duration_recorded_at is not UNSET:
            field_dict["build_duration_recorded_at"] = build_duration_recorded_at
        if progress is not UNSET:
            field_dict["progress"] = progress
        if error_message is not UNSET:
            field_dict["error_message"] = error_message

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deployment_commit import DeploymentCommit # noqa: PLC0415
        from ..models.deployment_progress import DeploymentProgress # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        frontend_id = UUID(d.pop("frontend_id"))




        project_id = UUID(d.pop("project_id"))




        operation = check_frontend_deployment_operation(d.pop("operation"))




        status = check_frontend_deployment_status(d.pop("status"))




        deploy_source = check_frontend_deployment_deploy_source(d.pop("deploy_source"))




        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))




        initiated_by = d.pop("initiated_by", UNSET)

        _commit = d.pop("commit", UNSET)
        commit: DeploymentCommit | Unset
        if isinstance(_commit,  Unset):
            commit = UNSET
        else:
            commit = DeploymentCommit.from_dict(_commit)




        _git_deployment_run_id = d.pop("git_deployment_run_id", UNSET)
        git_deployment_run_id: UUID | Unset
        if isinstance(_git_deployment_run_id,  Unset):
            git_deployment_run_id = UNSET
        else:
            git_deployment_run_id = UUID(_git_deployment_run_id)




        _source_deployment_id = d.pop("source_deployment_id", UNSET)
        source_deployment_id: UUID | Unset
        if isinstance(_source_deployment_id,  Unset):
            source_deployment_id = UNSET
        else:
            source_deployment_id = UUID(_source_deployment_id)




        site_url = d.pop("site_url", UNSET)

        build_duration_seconds = d.pop("build_duration_seconds", UNSET)

        build_count = d.pop("build_count", UNSET)

        _build_duration_recorded_at = d.pop("build_duration_recorded_at", UNSET)
        build_duration_recorded_at: datetime.datetime | Unset
        if isinstance(_build_duration_recorded_at,  Unset):
            build_duration_recorded_at = UNSET
        else:
            build_duration_recorded_at = datetime.datetime.fromisoformat(_build_duration_recorded_at)




        _progress = d.pop("progress", UNSET)
        progress: DeploymentProgress | Unset
        if isinstance(_progress,  Unset):
            progress = UNSET
        else:
            progress = DeploymentProgress.from_dict(_progress)




        error_message = d.pop("error_message", UNSET)

        frontend_deployment = cls(
            id=id,
            frontend_id=frontend_id,
            project_id=project_id,
            operation=operation,
            status=status,
            deploy_source=deploy_source,
            created_at=created_at,
            updated_at=updated_at,
            initiated_by=initiated_by,
            commit=commit,
            git_deployment_run_id=git_deployment_run_id,
            source_deployment_id=source_deployment_id,
            site_url=site_url,
            build_duration_seconds=build_duration_seconds,
            build_count=build_count,
            build_duration_recorded_at=build_duration_recorded_at,
            progress=progress,
            error_message=error_message,
        )


        frontend_deployment.additional_properties = d
        return frontend_deployment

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
