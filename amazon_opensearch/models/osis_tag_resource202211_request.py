from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .osis_tag import OsisTag, OsisTagDict


class OsisTagResource202211Request(SdkBaseModel):
    tags: list[OsisTag] = Field(alias="Tags")
    """The list of key-value tags to add to the pipeline."""


class OsisTagResource202211RequestDict(TypedDict):
    tags: list[OsisTagDict]
