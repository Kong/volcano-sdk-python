from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.issue_source import check_issue_source
from ..models.issue_source import IssueSource
from ..models.lavaflow_project_issue_state import check_lavaflow_project_issue_state
from ..models.lavaflow_project_issue_state import LavaflowProjectIssueState
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.lavaflow_resource_reference import LavaflowResourceReference





T = TypeVar("T", bound="LavaflowProjectIssue")



@_attrs_define
class LavaflowProjectIssue:
    """ An issue LavaFlow has taken on, or a written request waiting for its first run.

        Attributes:
            id (UUID):
            project_id (UUID):
            title (str):
            resource (LavaflowResourceReference): A function, durable function or frontend in the project, or the project of
                a user-reported problem.
            activity_at (datetime.datetime):
            state (LavaflowProjectIssueState):
            description (str | Unset): The text of a written request.
            slack_thread_url (str | Unset): A link to the original Slack thread when its source record is available.
            source (IssueSource | Unset): Where the issue came from: `runtime` for errors your code logged, `code_quality`
                for a LavaFlow Code Quality finding in code a deploy changed, `build` for deploys of one function or frontend
                that failed in its own build step, `report` for a problem reported for the project, such as through Slack, or
                `request` for an issue a person wrote with `POST /issues`. A later deploy that builds resolves a `build` issue.
                Deploys Volcano failed, such as a timeout or a refused build, never make one.
            run_id (UUID | Unset): The latest run for this issue.
            archived (bool | Unset): The issue was manually archived from the board.
            can_archive (bool | Unset): The issue is in a workflow state eligible for archiving.
            latest_activity (str | Unset): Latest action in the active run.
     """

    id: UUID
    project_id: UUID
    title: str
    resource: LavaflowResourceReference
    activity_at: datetime.datetime
    state: LavaflowProjectIssueState
    description: str | Unset = UNSET
    slack_thread_url: str | Unset = UNSET
    source: IssueSource | Unset = UNSET
    run_id: UUID | Unset = UNSET
    archived: bool | Unset = UNSET
    can_archive: bool | Unset = UNSET
    latest_activity: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.lavaflow_resource_reference import LavaflowResourceReference # noqa: PLC0415
        id = str(self.id)

        project_id = str(self.project_id)

        title = self.title

        resource = self.resource.to_dict()

        activity_at = self.activity_at.isoformat()

        state: str = self.state

        description = self.description

        slack_thread_url = self.slack_thread_url

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source


        run_id: str | Unset = UNSET
        if not isinstance(self.run_id, Unset):
            run_id = str(self.run_id)

        archived = self.archived

        can_archive = self.can_archive

        latest_activity = self.latest_activity


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "project_id": project_id,
            "title": title,
            "resource": resource,
            "activity_at": activity_at,
            "state": state,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if slack_thread_url is not UNSET:
            field_dict["slack_thread_url"] = slack_thread_url
        if source is not UNSET:
            field_dict["source"] = source
        if run_id is not UNSET:
            field_dict["run_id"] = run_id
        if archived is not UNSET:
            field_dict["archived"] = archived
        if can_archive is not UNSET:
            field_dict["can_archive"] = can_archive
        if latest_activity is not UNSET:
            field_dict["latest_activity"] = latest_activity

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lavaflow_resource_reference import LavaflowResourceReference # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        project_id = UUID(d.pop("project_id"))




        title = d.pop("title")

        resource = LavaflowResourceReference.from_dict(d.pop("resource"))




        activity_at = datetime.datetime.fromisoformat(d.pop("activity_at"))




        state = check_lavaflow_project_issue_state(d.pop("state"))




        description = d.pop("description", UNSET)

        slack_thread_url = d.pop("slack_thread_url", UNSET)

        _source = d.pop("source", UNSET)
        source: IssueSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = check_issue_source(_source)




        _run_id = d.pop("run_id", UNSET)
        run_id: UUID | Unset
        if isinstance(_run_id,  Unset):
            run_id = UNSET
        else:
            run_id = UUID(_run_id)




        archived = d.pop("archived", UNSET)

        can_archive = d.pop("can_archive", UNSET)

        latest_activity = d.pop("latest_activity", UNSET)

        lavaflow_project_issue = cls(
            id=id,
            project_id=project_id,
            title=title,
            resource=resource,
            activity_at=activity_at,
            state=state,
            description=description,
            slack_thread_url=slack_thread_url,
            source=source,
            run_id=run_id,
            archived=archived,
            can_archive=can_archive,
            latest_activity=latest_activity,
        )


        lavaflow_project_issue.additional_properties = d
        return lavaflow_project_issue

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
