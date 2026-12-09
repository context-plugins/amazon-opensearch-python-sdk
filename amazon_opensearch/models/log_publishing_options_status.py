from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_publishing_option import LogPublishingOption, LogPublishingOptionDict
from .option_status import OptionStatus, OptionStatusDict


class LogPublishingOptionsStatus(SdkBaseModel):
    options: Optional[dict[str, LogPublishingOption]] = Field(default=UNSET, alias="Options")
    """The log publishing options configured for the domain."""

    status: Optional[OptionStatus] = Field(default=UNSET, alias="Status")


class LogPublishingOptionsStatusDict(TypedDict):
    options: NotRequired[dict[str, LogPublishingOptionDict]]
    status: NotRequired[OptionStatusDict]
