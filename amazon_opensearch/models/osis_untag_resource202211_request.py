from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OsisUntagResource202211Request(SdkBaseModel):
    tag_keys: list[str] = Field(alias="TagKeys")
    """The tag keys to remove."""


class OsisUntagResource202211RequestDict(TypedDict):
    tag_keys: list[str]
