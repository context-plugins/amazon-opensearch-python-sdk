from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.skip_unavailable import SkipUnavailableOrStr


class CrossClusterSearchConnectionProperties(SdkBaseModel):
    skip_unavailable: Optional[SkipUnavailableOrStr] = Field(default=UNSET, alias="SkipUnavailable")
    """The status of the SkipUnavailable setting for the outbound connection. This feature allows you to specify some
    clusters as optional and ensure that your cross-cluster queries return partial results despite failures on one or
    more remote clusters."""


class CrossClusterSearchConnectionPropertiesDict(TypedDict):
    skip_unavailable: NotRequired[SkipUnavailableOrStr]
