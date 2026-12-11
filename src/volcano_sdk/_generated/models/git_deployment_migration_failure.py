from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.database_migration_run_error import DatabaseMigrationRunError
  from ..models.git_deployment_migration_failed_file import GitDeploymentMigrationFailedFile
  from ..models.resource_reference import ResourceReference





T = TypeVar("T", bound="GitDeploymentMigrationFailure")



@_attrs_define
class GitDeploymentMigrationFailure:
    """ The migration run that failed a deployment run, and the file whose SQL failed when one did. A Git deployment run or
    an import run carries it when its error code is `migration_failed` and a migration run it started failed. When
    migration runs on several databases failed, the first by database name. Nothing from the push deployed. Fix the file
    and push again: the next run applies only the files the database's history does not record.

        Attributes:
            migration_run_id (UUID): Get the whole run at `GET /projects/{id}/databases/{databaseName}/migration-
                runs/{runId}`.
            database (ResourceReference): Stable reference to a Volcano resource.
            error (DatabaseMigrationRunError): Why the run failed, or why its last attempt did.
            file (GitDeploymentMigrationFailedFile | Unset): The first file of the migration run whose own SQL failed.
                Absent when the run failed before any file's SQL did, such as for `checksum_mismatch` or `invalid_file`;
                `error.message` then names the files.
     """

    migration_run_id: UUID
    database: ResourceReference
    error: DatabaseMigrationRunError
    file: GitDeploymentMigrationFailedFile | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.database_migration_run_error import DatabaseMigrationRunError # noqa: PLC0415
        from ..models.git_deployment_migration_failed_file import GitDeploymentMigrationFailedFile # noqa: PLC0415
        from ..models.resource_reference import ResourceReference # noqa: PLC0415
        migration_run_id = str(self.migration_run_id)

        database = self.database.to_dict()

        error = self.error.to_dict()

        file: dict[str, Any] | Unset = UNSET
        if not isinstance(self.file, Unset):
            file = self.file.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "migration_run_id": migration_run_id,
            "database": database,
            "error": error,
        })
        if file is not UNSET:
            field_dict["file"] = file

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.database_migration_run_error import DatabaseMigrationRunError # noqa: PLC0415
        from ..models.git_deployment_migration_failed_file import GitDeploymentMigrationFailedFile # noqa: PLC0415
        from ..models.resource_reference import ResourceReference # noqa: PLC0415
        d = dict(src_dict)
        migration_run_id = UUID(d.pop("migration_run_id"))




        database = ResourceReference.from_dict(d.pop("database"))




        error = DatabaseMigrationRunError.from_dict(d.pop("error"))




        _file = d.pop("file", UNSET)
        file: GitDeploymentMigrationFailedFile | Unset
        if isinstance(_file,  Unset):
            file = UNSET
        else:
            file = GitDeploymentMigrationFailedFile.from_dict(_file)




        git_deployment_migration_failure = cls(
            migration_run_id=migration_run_id,
            database=database,
            error=error,
            file=file,
        )


        git_deployment_migration_failure.additional_properties = d
        return git_deployment_migration_failure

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
