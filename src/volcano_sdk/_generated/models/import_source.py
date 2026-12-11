from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.import_source_repository import ImportSourceRepository





T = TypeVar("T", bound="ImportSource")



@_attrs_define
class ImportSource:
    """ 
        Attributes:
            id (str): Provider identifier. For `github`, the repository's stable numeric GitHub ID.
            name (str): For `github`, the repository's `owner/name`.
            account_id (str): For `github`, the login of the account that owns the repository.
            framework (str): For `github`, empty in the source list and `nextjs` in a preflight report when the commit holds
                a supported frontend.
            repository (ImportSourceRepository | Unset): A GitHub repository the caller reaches through one of its Volcano
                GitHub App installations. Only `github` sources have one.
     """

    id: str
    name: str
    account_id: str
    framework: str
    repository: ImportSourceRepository | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_source_repository import ImportSourceRepository # noqa: PLC0415
        id = self.id

        name = self.name

        account_id = self.account_id

        framework = self.framework

        repository: dict[str, Any] | Unset = UNSET
        if not isinstance(self.repository, Unset):
            repository = self.repository.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "account_id": account_id,
            "framework": framework,
        })
        if repository is not UNSET:
            field_dict["repository"] = repository

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_source_repository import ImportSourceRepository # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        account_id = d.pop("account_id")

        framework = d.pop("framework")

        _repository = d.pop("repository", UNSET)
        repository: ImportSourceRepository | Unset
        if isinstance(_repository,  Unset):
            repository = UNSET
        else:
            repository = ImportSourceRepository.from_dict(_repository)




        import_source = cls(
            id=id,
            name=name,
            account_id=account_id,
            framework=framework,
            repository=repository,
        )


        import_source.additional_properties = d
        return import_source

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
