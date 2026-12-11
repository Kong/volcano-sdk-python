from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CreateGitDeploymentRunRequest")



@_attrs_define
class CreateGitDeploymentRunRequest:
    """ 
        Attributes:
            force (bool | Unset): Deploy every configured function and frontend, even one the project's `skip_unchanged`
                setting would leave on its current deployment. Applies to this run only. Default: False.
     """

    force: bool | Unset = False





    def to_dict(self) -> dict[str, Any]:
        force = self.force


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if force is not UNSET:
            field_dict["force"] = force

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        force = d.pop("force", UNSET)

        create_git_deployment_run_request = cls(
            force=force,
        )

        return create_git_deployment_run_request

