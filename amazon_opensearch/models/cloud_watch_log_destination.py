from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CloudWatchLogDestination(SdkBaseModel):
    log_group: str = Field(alias="LogGroup")
    """The name of the CloudWatch Logs group to send pipeline logs to. You can specify an existing log group or create a
    new one. For example, /aws/vendedlogs/OpenSearchService/pipelines."""


class CloudWatchLogDestinationDict(TypedDict):
    log_group: str
