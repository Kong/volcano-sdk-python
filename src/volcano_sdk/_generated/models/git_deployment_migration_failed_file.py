from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.database_migration_file_error import DatabaseMigrationFileError





T = TypeVar("T", bound="GitDeploymentMigrationFailedFile")



@_attrs_define
class GitDeploymentMigrationFailedFile:
    """ The first file of the migration run whose own SQL failed. Absent when the run failed before any file's SQL did, such
    as for `checksum_mismatch` or `invalid_file`; `error.message` then names the files.

        Attributes:
            name (str): The file's name under `volcano/migrations`, or under the database's directory there. Example:
                002_orders.sql.
            error (DatabaseMigrationFileError): The database's error for a `failed` file, or for an `unknown` file
                that runs outside a transaction, when a later attempt failed it after
                an earlier one may have run it. `message` is the database's own
                message and can quote values from the file or the data.
     """

    name: str
    error: DatabaseMigrationFileError
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.database_migration_file_error import DatabaseMigrationFileError # noqa: PLC0415
        name = self.name

        error = self.error.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "error": error,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.database_migration_file_error import DatabaseMigrationFileError # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name")

        error = DatabaseMigrationFileError.from_dict(d.pop("error"))




        git_deployment_migration_failed_file = cls(
            name=name,
            error=error,
        )


        git_deployment_migration_failed_file.additional_properties = d
        return git_deployment_migration_failed_file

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
