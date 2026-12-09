from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_direct_query_data_source import CloudWatchDirectQueryDataSource, CloudWatchDirectQueryDataSourceDict
from .prometheus_direct_query_data_source import PrometheusDirectQueryDataSource, PrometheusDirectQueryDataSourceDict
from .security_lake_direct_query_data_source import (
    SecurityLakeDirectQueryDataSource,
    SecurityLakeDirectQueryDataSourceDict,
)


class DirectQueryDataSourceType(SdkBaseModel):
    """Exactly one member is set."""

    cloud_watch_log: Optional[CloudWatchDirectQueryDataSource] = Field(default=UNSET, alias="CloudWatchLog")
    security_lake: Optional[SecurityLakeDirectQueryDataSource] = Field(default=UNSET, alias="SecurityLake")
    prometheus: Optional[PrometheusDirectQueryDataSource] = Field(default=UNSET, alias="Prometheus")


class DirectQueryDataSourceTypeDict(TypedDict):
    cloud_watch_log: NotRequired[CloudWatchDirectQueryDataSourceDict]
    security_lake: NotRequired[SecurityLakeDirectQueryDataSourceDict]
    prometheus: NotRequired[PrometheusDirectQueryDataSourceDict]
