from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.project_import_root_candidate import ProjectImportRootCandidate
  from ..models.project_import_scanned_frontend import ProjectImportScannedFrontend
  from ..models.project_import_scanned_function import ProjectImportScannedFunction
  from ..models.project_import_scanned_migrations import ProjectImportScannedMigrations
  from ..models.project_import_unsupported_item import ProjectImportUnsupportedItem





T = TypeVar("T", bound="ProjectImportSourceScan")



@_attrs_define
class ProjectImportSourceScan:
    """ `github` only. What the selected commit holds and what the import deploys from it, found by preparing the commit the
    way a deployment does.

        Attributes:
            repository_id (int):
            repository_full_name (str):
            installation_id (int):
            branch (str):
            commit_sha (str): The branch head the report describes. A push after preflight makes a start with this report's
                fingerprint stale.
            root_directory (str):
            app_root (str): The app root the scan used, relative to `root_directory`; empty for the root directory itself.
            functions (list[ProjectImportScannedFunction]): Functions under `volcano/functions`. Functions are never
                inferred from other layouts.
            frontends (list[ProjectImportScannedFrontend]): The app at the root directory, or each frontend
                `.volcano/source-layout.json` names. Only `supported` frontends deploy.
            migrations (list[ProjectImportScannedMigrations]): The SQL files under `migrations_directory`, grouped by
                database directory.
            sandboxes (list[str]):
            unsupported (list[ProjectImportUnsupportedItem]): What the import leaves out, each with the reason.
            deployable (bool): True when the commit holds at least one function or one supported frontend. A start is
                refused when it is false.
            candidates (list[ProjectImportRootCandidate]): Other settings for this commit that hold something a deployment
                would deploy, found below `root_directory`, sorted by path. The search looks two directory levels deep, and
                further for members of a workspace the root directory declares. It skips `node_modules`, build output, and
                directories whose names start with `.` or `_`. A source with `.volcano/source-layout.json` has none. A candidate
                is not checked as fully as the report: run preflight again with its `root_directory` and `app_root` to see what
                it deploys.
            migrations_directory (str | Unset): The directory, relative to the root directory, the migrations were read
                from: `volcano/migrations`, or `supabase/migrations` when `volcano/migrations` holds no SQL files. Supabase's
                directory is read flat: only its top-level `<timestamp>_<name>.sql` files, the ones the Supabase CLI applies,
                for one database, and a deployment keeps reading it. Absent when the commit has no migrations.
     """

    repository_id: int
    repository_full_name: str
    installation_id: int
    branch: str
    commit_sha: str
    root_directory: str
    app_root: str
    functions: list[ProjectImportScannedFunction]
    frontends: list[ProjectImportScannedFrontend]
    migrations: list[ProjectImportScannedMigrations]
    sandboxes: list[str]
    unsupported: list[ProjectImportUnsupportedItem]
    deployable: bool
    candidates: list[ProjectImportRootCandidate]
    migrations_directory: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.project_import_root_candidate import ProjectImportRootCandidate # noqa: PLC0415
        from ..models.project_import_scanned_frontend import ProjectImportScannedFrontend # noqa: PLC0415
        from ..models.project_import_scanned_function import ProjectImportScannedFunction # noqa: PLC0415
        from ..models.project_import_scanned_migrations import ProjectImportScannedMigrations # noqa: PLC0415
        from ..models.project_import_unsupported_item import ProjectImportUnsupportedItem # noqa: PLC0415
        repository_id = self.repository_id

        repository_full_name = self.repository_full_name

        installation_id = self.installation_id

        branch = self.branch

        commit_sha = self.commit_sha

        root_directory = self.root_directory

        app_root = self.app_root

        functions = []
        for functions_item_data in self.functions:
            functions_item = functions_item_data.to_dict()
            functions.append(functions_item)



        frontends = []
        for frontends_item_data in self.frontends:
            frontends_item = frontends_item_data.to_dict()
            frontends.append(frontends_item)



        migrations = []
        for migrations_item_data in self.migrations:
            migrations_item = migrations_item_data.to_dict()
            migrations.append(migrations_item)



        sandboxes = self.sandboxes



        unsupported = []
        for unsupported_item_data in self.unsupported:
            unsupported_item = unsupported_item_data.to_dict()
            unsupported.append(unsupported_item)



        deployable = self.deployable

        candidates = []
        for candidates_item_data in self.candidates:
            candidates_item = candidates_item_data.to_dict()
            candidates.append(candidates_item)



        migrations_directory = self.migrations_directory


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "repository_id": repository_id,
            "repository_full_name": repository_full_name,
            "installation_id": installation_id,
            "branch": branch,
            "commit_sha": commit_sha,
            "root_directory": root_directory,
            "app_root": app_root,
            "functions": functions,
            "frontends": frontends,
            "migrations": migrations,
            "sandboxes": sandboxes,
            "unsupported": unsupported,
            "deployable": deployable,
            "candidates": candidates,
        })
        if migrations_directory is not UNSET:
            field_dict["migrations_directory"] = migrations_directory

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_import_root_candidate import ProjectImportRootCandidate # noqa: PLC0415
        from ..models.project_import_scanned_frontend import ProjectImportScannedFrontend # noqa: PLC0415
        from ..models.project_import_scanned_function import ProjectImportScannedFunction # noqa: PLC0415
        from ..models.project_import_scanned_migrations import ProjectImportScannedMigrations # noqa: PLC0415
        from ..models.project_import_unsupported_item import ProjectImportUnsupportedItem # noqa: PLC0415
        d = dict(src_dict)
        repository_id = d.pop("repository_id")

        repository_full_name = d.pop("repository_full_name")

        installation_id = d.pop("installation_id")

        branch = d.pop("branch")

        commit_sha = d.pop("commit_sha")

        root_directory = d.pop("root_directory")

        app_root = d.pop("app_root")

        functions = []
        _functions = d.pop("functions")
        for functions_item_data in (_functions):
            functions_item = ProjectImportScannedFunction.from_dict(functions_item_data)



            functions.append(functions_item)


        frontends = []
        _frontends = d.pop("frontends")
        for frontends_item_data in (_frontends):
            frontends_item = ProjectImportScannedFrontend.from_dict(frontends_item_data)



            frontends.append(frontends_item)


        migrations = []
        _migrations = d.pop("migrations")
        for migrations_item_data in (_migrations):
            migrations_item = ProjectImportScannedMigrations.from_dict(migrations_item_data)



            migrations.append(migrations_item)


        sandboxes = cast(list[str], d.pop("sandboxes"))


        unsupported = []
        _unsupported = d.pop("unsupported")
        for unsupported_item_data in (_unsupported):
            unsupported_item = ProjectImportUnsupportedItem.from_dict(unsupported_item_data)



            unsupported.append(unsupported_item)


        deployable = d.pop("deployable")

        candidates = []
        _candidates = d.pop("candidates")
        for candidates_item_data in (_candidates):
            candidates_item = ProjectImportRootCandidate.from_dict(candidates_item_data)



            candidates.append(candidates_item)


        migrations_directory = d.pop("migrations_directory", UNSET)

        project_import_source_scan = cls(
            repository_id=repository_id,
            repository_full_name=repository_full_name,
            installation_id=installation_id,
            branch=branch,
            commit_sha=commit_sha,
            root_directory=root_directory,
            app_root=app_root,
            functions=functions,
            frontends=frontends,
            migrations=migrations,
            sandboxes=sandboxes,
            unsupported=unsupported,
            deployable=deployable,
            candidates=candidates,
            migrations_directory=migrations_directory,
        )


        project_import_source_scan.additional_properties = d
        return project_import_source_scan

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
