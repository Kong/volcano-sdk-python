from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="ImportSourceRepository")



@_attrs_define
class ImportSourceRepository:
    """ A GitHub repository the caller reaches through one of its Volcano GitHub App installations. Only `github` sources
    have one.

        Attributes:
            installation_id (int):
            account_login (str):
            full_name (str):
            default_branch (str): The branch an import deploys when the request names none.
            private (bool):
            empty (bool): True when the repository has no commits. An empty repository cannot be imported.
     """

    installation_id: int
    account_login: str
    full_name: str
    default_branch: str
    private: bool
    empty: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        installation_id = self.installation_id

        account_login = self.account_login

        full_name = self.full_name

        default_branch = self.default_branch

        private = self.private

        empty = self.empty


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "installation_id": installation_id,
            "account_login": account_login,
            "full_name": full_name,
            "default_branch": default_branch,
            "private": private,
            "empty": empty,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        installation_id = d.pop("installation_id")

        account_login = d.pop("account_login")

        full_name = d.pop("full_name")

        default_branch = d.pop("default_branch")

        private = d.pop("private")

        empty = d.pop("empty")

        import_source_repository = cls(
            installation_id=installation_id,
            account_login=account_login,
            full_name=full_name,
            default_branch=default_branch,
            private=private,
            empty=empty,
        )


        import_source_repository.additional_properties = d
        return import_source_repository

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
