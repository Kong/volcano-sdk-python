from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="JiraPairing")



@_attrs_define
class JiraPairing:
    """ 
        Attributes:
            id (UUID):
            verified (bool):
            expires_at (datetime.datetime):
            display_name (str | Unset):
            site_name (str | Unset):
            jira_project_key (str | Unset):
     """

    id: UUID
    verified: bool
    expires_at: datetime.datetime
    display_name: str | Unset = UNSET
    site_name: str | Unset = UNSET
    jira_project_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        verified = self.verified

        expires_at = self.expires_at.isoformat()

        display_name = self.display_name

        site_name = self.site_name

        jira_project_key = self.jira_project_key


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "verified": verified,
            "expires_at": expires_at,
        })
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if site_name is not UNSET:
            field_dict["site_name"] = site_name
        if jira_project_key is not UNSET:
            field_dict["jira_project_key"] = jira_project_key

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        verified = d.pop("verified")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))




        display_name = d.pop("display_name", UNSET)

        site_name = d.pop("site_name", UNSET)

        jira_project_key = d.pop("jira_project_key", UNSET)

        jira_pairing = cls(
            id=id,
            verified=verified,
            expires_at=expires_at,
            display_name=display_name,
            site_name=site_name,
            jira_project_key=jira_project_key,
        )


        jira_pairing.additional_properties = d
        return jira_pairing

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
