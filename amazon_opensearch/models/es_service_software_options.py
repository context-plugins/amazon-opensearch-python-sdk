from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.update_status import UpdateStatusOrStr


class EsServiceSoftwareOptions(SdkBaseModel):
    current_version: Optional[str] = Field(default=UNSET, alias="CurrentVersion")
    """The current service software version that is present on the domain."""

    new_version: Optional[str] = Field(default=UNSET, alias="NewVersion")
    """The new service software version if one is available."""

    update_available: Optional[bool] = Field(default=UNSET, alias="UpdateAvailable")
    """True if you are able to update you service software version. False if you are not able to update your service
    software version."""

    cancellable: Optional[bool] = Field(default=UNSET, alias="Cancellable")
    """True if you are able to cancel your service software version update. False if you are not able to cancel your
    service software version."""

    update_status: Optional[UpdateStatusOrStr] = Field(default=UNSET, alias="UpdateStatus")
    """The status of your service software update. This field can take the following values: ELIGIBLE, PENDING_UPDATE,
    IN_PROGRESS, COMPLETED, and NOT_ELIGIBLE."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the UpdateStatus."""

    automated_update_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AutomatedUpdateDate")
    """Timestamp, in Epoch time, until which you can manually request a service software update. After this date, we
    automatically update your service software."""

    optional_deployment: Optional[bool] = Field(default=UNSET, alias="OptionalDeployment")
    """True if a service software is never automatically updated. False if a service software is automatically updated
    after AutomatedUpdateDate."""


class EsServiceSoftwareOptionsDict(TypedDict):
    current_version: NotRequired[str]
    new_version: NotRequired[str]
    update_available: NotRequired[bool]
    cancellable: NotRequired[bool]
    update_status: NotRequired[UpdateStatusOrStr]
    description: NotRequired[str]
    automated_update_date: NotRequired[RFC3339DateTime]
    optional_deployment: NotRequired[bool]
