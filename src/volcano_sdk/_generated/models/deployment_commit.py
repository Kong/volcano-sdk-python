from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.deployment_commit_verification import check_deployment_commit_verification
from ..models.deployment_commit_verification import DeploymentCommitVerification
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="DeploymentCommit")



@_attrs_define
class DeploymentCommit:
    """ The commit the deployment's source came from: the commit a deploy client reported, or for a deployment a Git
    deployment run made, the commit the run deployed. Absent when there is neither. A frontend deployment that publishes
    another deployment's build carries the commit that deployment's client reported; one that publishes a Git deployment
    run's build has none.

        Attributes:
            repository (str): GitHub repository as `owner/name`, normalized from what the client sent. Example: acme/app.
            sha (str): Full commit ID.
            dirty (bool): `true` when the client reported that the uploaded files differ from the commit, or Volcano found
                an uploaded file in the project's root directory that the commit does not hold, so the deployed code may differ
                from the commit.
            verified (bool): `true` only when `verification` is `files`: Volcano confirmed that the deployed files are the
                commit's. A commit verified at the `repository` level is not `verified`.
            verification (DeploymentCommitVerification): What Volcano confirmed about the commit, through the project's
                GitHub connection, when it recorded the deployment. `files`: `repository` is the project's connected repository,
                `sha` is on its production branch, every uploaded file is the commit's file at its path, and the upload holds
                the commit's files under its root but those deploy clients leave out. Only a frontend upload is checked this
                far. `repository`: `repository` is the project's connected repository and `sha` is on its production branch, but
                the uploaded files were not compared with the commit, since a function upload holds build output rather than the
                repository's layout. Only a function upload the client reports clean is checked at this level. `none`: Volcano
                confirmed nothing, as for a commit the client reports dirty, one from another branch or repository, one from a
                project without a connection, or one it couldn't check in time. A Git deployment run's commit is `files`: the
                run fetched the commit's files from the connected repository itself.
            branch (str | Unset): The branch a Git deployment run deployed the commit from. Absent for a commit a deploy
                client reported. Example: main.
     """

    repository: str
    sha: str
    dirty: bool
    verified: bool
    verification: DeploymentCommitVerification
    branch: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        repository = self.repository

        sha = self.sha

        dirty = self.dirty

        verified = self.verified

        verification: str = self.verification

        branch = self.branch


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "repository": repository,
            "sha": sha,
            "dirty": dirty,
            "verified": verified,
            "verification": verification,
        })
        if branch is not UNSET:
            field_dict["branch"] = branch

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repository = d.pop("repository")

        sha = d.pop("sha")

        dirty = d.pop("dirty")

        verified = d.pop("verified")

        verification = check_deployment_commit_verification(d.pop("verification"))




        branch = d.pop("branch", UNSET)

        deployment_commit = cls(
            repository=repository,
            sha=sha,
            dirty=dirty,
            verified=verified,
            verification=verification,
            branch=branch,
        )


        deployment_commit.additional_properties = d
        return deployment_commit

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
