from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ingestion_alert import IngestionAlert, IngestionAlertDict
from .ingestion_failure_reason import IngestionFailureReason, IngestionFailureReasonDict
from .ingestion_job_source import IngestionJobSource, IngestionJobSourceDict
from .ingestion_statistics import IngestionStatistics, IngestionStatisticsDict


class IngestionJobDetail(SdkBaseModel):
    ingestion_job_id: Optional[str] = Field(default=UNSET, alias="ingestionJobId")
    """The unique identifier of the ingestion job."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the ingestion job."""

    collection_id: Optional[str] = Field(default=UNSET, alias="collectionId")
    """The unique identifier of the collection that the ingestion job belongs to."""

    ingestion_job_name: Optional[str] = Field(default=UNSET, alias="ingestionJobName")
    """The name of the ingestion job."""

    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the index that documents are ingested into."""

    failure_index_name: Optional[str] = Field(default=UNSET, alias="failureIndexName")
    """The name of the index where documents that fail to be ingested are recorded."""

    source: Optional[IngestionJobSource] = UNSET
    status: Optional[str] = UNSET
    """The current lifecycle status of the ingestion job. For example, CREATING, ACTIVE, COMPLETED, or CANCELLED."""

    state: Optional[str] = UNSET
    """The current processing state of the ingestion job. For example, SCANNING, INGESTION_IN_PROGRESS, or
    INGESTION_COMPLETE."""

    statistics: Optional[IngestionStatistics] = UNSET
    revision: Optional[int] = UNSET
    """The revision number of the ingestion job."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The date and time when the ingestion job was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The date and time when the ingestion job was last updated."""

    failure_reasons: Optional[list[IngestionFailureReason]] = Field(default=UNSET, alias="failureReasons")
    """The reasons that the ingestion job reached a terminal failure state, if applicable."""

    active_alerts: Optional[list[IngestionAlert]] = Field(default=UNSET, alias="activeAlerts")
    """Active alerts about operational issues that currently affect the ingestion job. Alerts are cleared when the issue
    is resolved."""


class IngestionJobDetailDict(TypedDict):
    ingestion_job_id: NotRequired[str]
    arn: NotRequired[str]
    collection_id: NotRequired[str]
    ingestion_job_name: NotRequired[str]
    index_name: NotRequired[str]
    failure_index_name: NotRequired[str]
    source: NotRequired[IngestionJobSourceDict]
    status: NotRequired[str]
    state: NotRequired[str]
    statistics: NotRequired[IngestionStatisticsDict]
    revision: NotRequired[int]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    failure_reasons: NotRequired[list[IngestionFailureReasonDict]]
    active_alerts: NotRequired[list[IngestionAlertDict]]
