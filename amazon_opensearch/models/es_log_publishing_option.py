from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsLogPublishingOption(SdkBaseModel):
    cloud_watch_logs_log_group_arn: Optional[str] = Field(default=UNSET, alias="CloudWatchLogsLogGroupArn")
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies whether given log publishing option is enabled or not."""


class EsLogPublishingOptionDict(TypedDict):
    cloud_watch_logs_log_group_arn: NotRequired[str]
    enabled: NotRequired[bool]
