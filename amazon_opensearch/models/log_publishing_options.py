from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_log_destination import CloudWatchLogDestination, CloudWatchLogDestinationDict


class LogPublishingOptions(SdkBaseModel):
    is_logging_enabled: Optional[bool] = Field(default=UNSET, alias="IsLoggingEnabled")
    """Whether logs should be published."""

    cloud_watch_log_destination: Optional[CloudWatchLogDestination] = Field(
        default=UNSET, alias="CloudWatchLogDestination"
    )


class LogPublishingOptionsDict(TypedDict):
    is_logging_enabled: NotRequired[bool]
    cloud_watch_log_destination: NotRequired[CloudWatchLogDestinationDict]
