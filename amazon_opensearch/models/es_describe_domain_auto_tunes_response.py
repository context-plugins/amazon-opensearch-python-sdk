from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_auto_tune import EsAutoTune, EsAutoTuneDict


class EsDescribeDomainAutoTunesResponse(SdkBaseModel):
    auto_tunes: Optional[list[EsAutoTune]] = Field(default=UNSET, alias="AutoTunes")
    """Specifies the list of setting adjustments that Auto-Tune has made to the domain. See the Developer Guide for more
    information."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specifies an identifier to allow retrieval of paginated results."""


class EsDescribeDomainAutoTunesResponseDict(TypedDict):
    auto_tunes: NotRequired[list[EsAutoTuneDict]]
    next_token: NotRequired[str]
