from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogPublishingOption(SdkBaseModel):
    cloud_watch_logs_log_group_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogsLogGroupArn")
    """The Amazon Resource Name (ARN) of the CloudWatch Logs group to publish logs to."""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Whether the log should be published."""


class LogPublishingOptionDict(TypedDict):
    cloud_watch_logs_log_group_arn: NotRequired[str]
    enabled: NotRequired[bool]
