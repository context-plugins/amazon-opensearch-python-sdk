from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .key_store_access_option import KeyStoreAccessOption, KeyStoreAccessOptionDict


class PackageAssociationConfiguration(SdkBaseModel):
    key_store_access_option: Optional[KeyStoreAccessOption] = Field(default=UNSET, alias="KeyStoreAccessOption")


class PackageAssociationConfigurationDict(TypedDict):
    key_store_access_option: NotRequired[KeyStoreAccessOptionDict]
