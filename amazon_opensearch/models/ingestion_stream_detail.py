from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ingestion_alert import IngestionAlert, IngestionAlertDict
from .ingestion_failure_reason import IngestionFailureReason, IngestionFailureReasonDict
from .ingestion_statistics import IngestionStatistics, IngestionStatisticsDict
from .ingestion_stream_source import IngestionStreamSource, IngestionStreamSourceDict


class IngestionStreamDetail(SdkBaseModel):
    ingestion_stream_id: Optional[str] = Field(default=UNSET, alias="ingestionStreamId")
    """The unique identifier of the ingestion stream."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the ingestion stream."""

    collection_id: Optional[str] = Field(default=UNSET, alias="collectionId")
    """The unique identifier of the collection that the ingestion stream belongs to."""

    ingestion_stream_name: Optional[str] = Field(default=UNSET, alias="ingestionStreamName")
    """The name of the ingestion stream."""

    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the index that documents are ingested into."""

    failure_index_name: Optional[str] = Field(default=UNSET, alias="failureIndexName")
    """The name of the index where documents that fail to be ingested are recorded."""

    source: Optional[IngestionStreamSource] = UNSET
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role that OpenSearch Serverless assumes to read data from the
    source."""

    status: Optional[str] = UNSET
    """The current lifecycle status of the ingestion stream. For example, CREATING, ACTIVE, or DELETING."""

    state: Optional[str] = UNSET
    """The current processing state of the ingestion stream. For example, STARTING or INGESTION_IN_PROGRESS."""

    statistics: Optional[IngestionStatistics] = UNSET
    revision: Optional[int] = UNSET
    """The revision number of the ingestion stream."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The date and time when the ingestion stream was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The date and time when the ingestion stream was last updated."""

    failure_reasons: Optional[list[IngestionFailureReason]] = Field(default=UNSET, alias="failureReasons")
    """The reasons that the ingestion stream reached a terminal failure state, if applicable."""

    active_alerts: Optional[list[IngestionAlert]] = Field(default=UNSET, alias="activeAlerts")
    """Active alerts about operational issues that currently affect the ingestion stream. Alerts are cleared when the
    issue is resolved."""


class IngestionStreamDetailDict(TypedDict):
    ingestion_stream_id: NotRequired[str]
    arn: NotRequired[str]
    collection_id: NotRequired[str]
    ingestion_stream_name: NotRequired[str]
    index_name: NotRequired[str]
    failure_index_name: NotRequired[str]
    source: NotRequired[IngestionStreamSourceDict]
    role_arn: NotRequired[str]
    status: NotRequired[str]
    state: NotRequired[str]
    statistics: NotRequired[IngestionStatisticsDict]
    revision: NotRequired[int]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    failure_reasons: NotRequired[list[IngestionFailureReasonDict]]
    active_alerts: NotRequired[list[IngestionAlertDict]]
