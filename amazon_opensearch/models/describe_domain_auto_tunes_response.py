from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_tune import AutoTune, AutoTuneDict


class DescribeDomainAutoTunesResponse(SdkBaseModel):
    auto_tunes: Optional[list[AutoTune]] = Field(default=UNSET, alias="AutoTunes")
    """The list of setting adjustments that Auto-Tune has made to the domain."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class DescribeDomainAutoTunesResponseDict(TypedDict):
    auto_tunes: NotRequired[list[AutoTuneDict]]
    next_token: NotRequired[str]
