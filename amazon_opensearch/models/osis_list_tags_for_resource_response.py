from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .osis_tag import OsisTag, OsisTagDict


class OsisListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[OsisTag]] = Field(default=UNSET, alias="Tags")
    """A list of tags associated with the given pipeline."""


class OsisListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[OsisTagDict]]
