from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_open_search_service_osis_api import StatusAmazonOpenSearchServiceOsisApiOrStr
from .osis_change_progress_stage import OsisChangeProgressStage, OsisChangeProgressStageDict


class ChangeProgressStatus(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time at which the configuration change is made on the pipeline."""

    status: Optional[StatusAmazonOpenSearchServiceOsisApiOrStr] = Field(default=UNSET, alias="Status")
    """The overall status of the pipeline configuration change."""

    total_number_of_stages: Optional[int] = Field(default=UNSET, alias="TotalNumberOfStages")
    """The total number of stages required for the pipeline configuration change."""

    change_progress_stages: Optional[list[OsisChangeProgressStage]] = Field(default=UNSET, alias="ChangeProgressStages")
    """Information about the stages that the pipeline is going through to perform the configuration change."""


class ChangeProgressStatusDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAmazonOpenSearchServiceOsisApiOrStr]
    total_number_of_stages: NotRequired[int]
    change_progress_stages: NotRequired[list[OsisChangeProgressStageDict]]
