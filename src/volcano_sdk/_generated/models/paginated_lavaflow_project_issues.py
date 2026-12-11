from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.lavaflow_project_issue import LavaflowProjectIssue
  from ..models.paginated_lavaflow_project_issues_realtime import PaginatedLavaflowProjectIssuesRealtime





T = TypeVar("T", bound="PaginatedLavaflowProjectIssues")



@_attrs_define
class PaginatedLavaflowProjectIssues:
    """ 
        Attributes:
            data (list[LavaflowProjectIssue]):
            can_manage_archive (bool | Unset): The caller can manage shared board visibility.
            next_cursor (str | Unset): An opaque cursor for the same project and view or finished filter.
            realtime (PaginatedLavaflowProjectIssuesRealtime | Unset):
     """

    data: list[LavaflowProjectIssue]
    can_manage_archive: bool | Unset = UNSET
    next_cursor: str | Unset = UNSET
    realtime: PaginatedLavaflowProjectIssuesRealtime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.lavaflow_project_issue import LavaflowProjectIssue # noqa: PLC0415
        from ..models.paginated_lavaflow_project_issues_realtime import PaginatedLavaflowProjectIssuesRealtime # noqa: PLC0415
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)



        can_manage_archive = self.can_manage_archive

        next_cursor = self.next_cursor

        realtime: dict[str, Any] | Unset = UNSET
        if not isinstance(self.realtime, Unset):
            realtime = self.realtime.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
        })
        if can_manage_archive is not UNSET:
            field_dict["can_manage_archive"] = can_manage_archive
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor
        if realtime is not UNSET:
            field_dict["realtime"] = realtime

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lavaflow_project_issue import LavaflowProjectIssue # noqa: PLC0415
        from ..models.paginated_lavaflow_project_issues_realtime import PaginatedLavaflowProjectIssuesRealtime # noqa: PLC0415
        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in (_data):
            data_item = LavaflowProjectIssue.from_dict(data_item_data)



            data.append(data_item)


        can_manage_archive = d.pop("can_manage_archive", UNSET)

        next_cursor = d.pop("next_cursor", UNSET)

        _realtime = d.pop("realtime", UNSET)
        realtime: PaginatedLavaflowProjectIssuesRealtime | Unset
        if isinstance(_realtime,  Unset):
            realtime = UNSET
        else:
            realtime = PaginatedLavaflowProjectIssuesRealtime.from_dict(_realtime)




        paginated_lavaflow_project_issues = cls(
            data=data,
            can_manage_archive=can_manage_archive,
            next_cursor=next_cursor,
            realtime=realtime,
        )


        paginated_lavaflow_project_issues.additional_properties = d
        return paginated_lavaflow_project_issues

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
