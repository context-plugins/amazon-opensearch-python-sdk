from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ColdStorageOptions(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Whether to enable or disable cold storage on the domain. You must enable UltraWarm storage to enable cold
    storage."""


class ColdStorageOptionsDict(TypedDict):
    enabled: bool
