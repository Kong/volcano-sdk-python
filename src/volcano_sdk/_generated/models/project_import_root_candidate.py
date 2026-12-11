from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_import_root_candidate_reason import check_project_import_root_candidate_reason
from ..models.project_import_root_candidate_reason import ProjectImportRootCandidateReason
from typing import cast






T = TypeVar("T", bound="ProjectImportRootCandidate")



@_attrs_define
class ProjectImportRootCandidate:
    """ A `root_directory` and `app_root` to import instead. A Next.js app in a workspace has the workspace root as its root
    directory and its own directory as the app root, because a deployment receives only the root directory and the app
    installs from its workspace. Any other app, and a `volcano/functions` directory, is its own root directory.

        Attributes:
            root_directory (str): Relative to the repository root; empty for the repository root.
            app_root (str): Relative to `root_directory`; empty for none.
            reasons (list[ProjectImportRootCandidateReason]): What it holds: `nextjs_app`, a Next.js app the frontend build
                supports; `volcano_functions`, a `volcano/functions` directory with at least one function.
     """

    root_directory: str
    app_root: str
    reasons: list[ProjectImportRootCandidateReason]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        root_directory = self.root_directory

        app_root = self.app_root

        reasons = []
        for reasons_item_data in self.reasons:
            reasons_item: str = reasons_item_data
            reasons.append(reasons_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "root_directory": root_directory,
            "app_root": app_root,
            "reasons": reasons,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        root_directory = d.pop("root_directory")

        app_root = d.pop("app_root")

        reasons = []
        _reasons = d.pop("reasons")
        for reasons_item_data in (_reasons):
            reasons_item = check_project_import_root_candidate_reason(reasons_item_data)



            reasons.append(reasons_item)


        project_import_root_candidate = cls(
            root_directory=root_directory,
            app_root=app_root,
            reasons=reasons,
        )


        project_import_root_candidate.additional_properties = d
        return project_import_root_candidate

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
