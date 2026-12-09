from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .change_progress_stage import ChangeProgressStage, ChangeProgressStageDict
from .cloned_blue_green_upgrade_details import ClonedBlueGreenUpgradeDetails, ClonedBlueGreenUpgradeDetailsDict
from .enums.config_change_status import ConfigChangeStatusOrStr
from .enums.initiated_by import InitiatedByOrStr
from .enums.status_amazon_open_search_service_es_api import StatusAmazonOpenSearchServiceEsApiOrStr
from .validation_failure_amazon_open_search_service_es_api import (
    ValidationFailureAmazonOpenSearchServiceEsApi,
    ValidationFailureAmazonOpenSearchServiceEsApiDict,
)


class ChangeProgressStatusDetails(SdkBaseModel):
    change_id: Optional[str] = Field(default=UNSET, alias="ChangeId")
    """The unique change identifier associated with a specific domain configuration change."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time at which the configuration change is made on the domain."""

    status: Optional[StatusAmazonOpenSearchServiceEsApiOrStr] = Field(default=UNSET, alias="Status")
    """The overall status of the domain configuration change."""

    pending_properties: Optional[list[str]] = Field(default=UNSET, alias="PendingProperties")
    """The list of properties in the domain configuration change that are still pending."""

    completed_properties: Optional[list[str]] = Field(default=UNSET, alias="CompletedProperties")
    """The list of properties in the domain configuration change that have completed."""

    total_number_of_stages: Optional[int] = Field(default=UNSET, alias="TotalNumberOfStages")
    """The total number of stages required for the configuration change."""

    change_progress_stages: Optional[list[ChangeProgressStage]] = Field(default=UNSET, alias="ChangeProgressStages")
    """The specific stages that the domain is going through to perform the configuration change."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The last time that the status of the configuration change was updated."""

    config_change_status: Optional[ConfigChangeStatusOrStr] = Field(default=UNSET, alias="ConfigChangeStatus")
    """The current status of the configuration change."""

    initiated_by: Optional[InitiatedByOrStr] = Field(default=UNSET, alias="InitiatedBy")
    """The IAM principal who initiated the configuration change."""

    cloned_blue_green_upgrade_details: Optional[ClonedBlueGreenUpgradeDetails] = Field(
        default=UNSET, alias="ClonedBlueGreenUpgradeDetails"
    )
    validation_failures: Optional[list[ValidationFailureAmazonOpenSearchServiceEsApi]] = Field(
        default=UNSET, alias="ValidationFailures"
    )
    """The validation failures that occurred as a result of the configuration change."""

    accepted_warnings: Optional[list[str]] = Field(default=UNSET, alias="AcceptedWarnings")
    """The list of advisory warning codes that were accepted for the configuration change."""


class ChangeProgressStatusDetailsDict(TypedDict):
    change_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAmazonOpenSearchServiceEsApiOrStr]
    pending_properties: NotRequired[list[str]]
    completed_properties: NotRequired[list[str]]
    total_number_of_stages: NotRequired[int]
    change_progress_stages: NotRequired[list[ChangeProgressStageDict]]
    last_updated_time: NotRequired[RFC3339DateTime]
    config_change_status: NotRequired[ConfigChangeStatusOrStr]
    initiated_by: NotRequired[InitiatedByOrStr]
    cloned_blue_green_upgrade_details: NotRequired[ClonedBlueGreenUpgradeDetailsDict]
    validation_failures: NotRequired[list[ValidationFailureAmazonOpenSearchServiceEsApiDict]]
    accepted_warnings: NotRequired[list[str]]
