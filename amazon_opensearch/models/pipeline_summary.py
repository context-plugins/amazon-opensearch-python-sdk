from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_creating_updating import StatusCreatingUpdatingOrStr
from .osis_tag import OsisTag, OsisTagDict
from .pipeline_destination import PipelineDestination, PipelineDestinationDict
from .pipeline_status_reason import PipelineStatusReason, PipelineStatusReasonDict


class PipelineSummary(SdkBaseModel):
    status: Optional[StatusCreatingUpdatingOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the pipeline."""

    status_reason: Optional[PipelineStatusReason] = Field(default=UNSET, alias="StatusReason")
    pipeline_name: Optional[str] = Field(default=UNSET, alias="PipelineName")
    """The name of the pipeline."""

    pipeline_arn: Optional[str] = Field(default=UNSET, alias="PipelineArn")
    """The Amazon Resource Name (ARN) of the pipeline."""

    min_units: Optional[int] = Field(default=UNSET, alias="MinUnits")
    """The minimum pipeline capacity, in Ingestion Compute Units (ICUs)."""

    max_units: Optional[int] = Field(default=UNSET, alias="MaxUnits")
    """The maximum pipeline capacity, in Ingestion Compute Units (ICUs)."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time when the pipeline was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The date and time when the pipeline was last updated."""

    destinations: Optional[list[PipelineDestination]] = Field(default=UNSET, alias="Destinations")
    """A list of destinations to which the pipeline writes data."""

    tags: Optional[list[OsisTag]] = Field(default=UNSET, alias="Tags")
    """A list of tags associated with the given pipeline."""


class PipelineSummaryDict(TypedDict):
    status: NotRequired[StatusCreatingUpdatingOrStr]
    status_reason: NotRequired[PipelineStatusReasonDict]
    pipeline_name: NotRequired[str]
    pipeline_arn: NotRequired[str]
    min_units: NotRequired[int]
    max_units: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    destinations: NotRequired[list[PipelineDestinationDict]]
    tags: NotRequired[list[OsisTagDict]]
