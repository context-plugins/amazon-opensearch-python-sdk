from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.update_status_amazon_open_search_service_open_search_api import (
    UpdateStatusAmazonOpenSearchServiceOpenSearchApiOrStr,
)


class ServiceSoftwareOptions(SdkBaseModel):
    current_version: Optional[str] = Field(default=UNSET, alias="CurrentVersion")
    """The current service software version present on the domain."""

    new_version: Optional[str] = Field(default=UNSET, alias="NewVersion")
    """The new service software version, if one is available."""

    update_available: Optional[bool] = Field(default=UNSET, alias="UpdateAvailable")
    """True if you're able to update your service software version. False if you can't update your service software
    version."""

    cancellable: Optional[bool] = Field(default=UNSET, alias="Cancellable")
    """True if you're able to cancel your service software version update. False if you can't cancel your service
    software update."""

    update_status: Optional[UpdateStatusAmazonOpenSearchServiceOpenSearchApiOrStr] = Field(
        default=UNSET, alias="UpdateStatus"
    )
    """The status of your service software update."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the service software update status."""

    automated_update_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AutomatedUpdateDate")
    """The timestamp, in Epoch time, until which you can manually request a service software update. After this date, we
    automatically update your service software."""

    optional_deployment: Optional[bool] = Field(default=UNSET, alias="OptionalDeployment")
    """True if a service software is never automatically updated. False if a service software is automatically updated
    after the automated update date."""


class ServiceSoftwareOptionsDict(TypedDict):
    current_version: NotRequired[str]
    new_version: NotRequired[str]
    update_available: NotRequired[bool]
    cancellable: NotRequired[bool]
    update_status: NotRequired[UpdateStatusAmazonOpenSearchServiceOpenSearchApiOrStr]
    description: NotRequired[str]
    automated_update_date: NotRequired[RFC3339DateTime]
    optional_deployment: NotRequired[bool]
