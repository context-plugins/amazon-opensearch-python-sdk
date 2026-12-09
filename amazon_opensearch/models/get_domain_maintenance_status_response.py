from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_get_domain_maintenance_status_response import ActionGetDomainMaintenanceStatusResponseOrStr
from .enums.status_get_domain_maintenance_status_response import StatusGetDomainMaintenanceStatusResponseOrStr


class GetDomainMaintenanceStatusResponse(SdkBaseModel):
    status: Optional[StatusGetDomainMaintenanceStatusResponseOrStr] = Field(default=UNSET, alias="Status")
    """The status of the maintenance action."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message of the maintenance action."""

    node_id: Optional[str] = Field(default=UNSET, alias="NodeId")
    """The node ID of the maintenance action."""

    action: Optional[ActionGetDomainMaintenanceStatusResponseOrStr] = Field(default=UNSET, alias="Action")
    """The action name."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The time at which the action was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The time at which the action was updated."""


class GetDomainMaintenanceStatusResponseDict(TypedDict):
    status: NotRequired[StatusGetDomainMaintenanceStatusResponseOrStr]
    status_message: NotRequired[str]
    node_id: NotRequired[str]
    action: NotRequired[ActionGetDomainMaintenanceStatusResponseOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
