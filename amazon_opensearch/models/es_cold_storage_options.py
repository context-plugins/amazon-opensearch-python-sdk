from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EsColdStorageOptions(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Enable cold storage option. Accepted values true or false"""


class EsColdStorageOptionsDict(TypedDict):
    enabled: bool
