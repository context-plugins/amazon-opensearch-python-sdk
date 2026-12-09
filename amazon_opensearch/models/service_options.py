from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceOptions(SdkBaseModel):
    supported_regions: Optional[list[str]] = Field(default=UNSET, alias="SupportedRegions")
    """The list of supported Regions for the service."""


class ServiceOptionsDict(TypedDict):
    supported_regions: NotRequired[list[str]]
