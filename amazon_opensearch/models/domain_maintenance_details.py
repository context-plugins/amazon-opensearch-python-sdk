from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_amazon_open_search_service_operations_api import ActionAmazonOpenSearchServiceOperationsApiOrStr
from .enums.status_domain_maintenance_details import StatusDomainMaintenanceDetailsOrStr


class DomainMaintenanceDetails(SdkBaseModel):
    maintenance_id: Optional[str] = Field(default=UNSET, alias="MaintenanceId")
    """The ID of the requested action."""

    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The name of the domain."""

    action: Optional[ActionAmazonOpenSearchServiceOperationsApiOrStr] = Field(default=UNSET, alias="Action")
    """The name of the action."""

    node_id: Optional[str] = Field(default=UNSET, alias="NodeId")
    """The ID of the data node."""

    status: Optional[StatusDomainMaintenanceDetailsOrStr] = Field(default=UNSET, alias="Status")
    """The status of the action."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message for the action."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The time at which the action was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The time at which the action was updated."""


class DomainMaintenanceDetailsDict(TypedDict):
    maintenance_id: NotRequired[str]
    domain_name: NotRequired[str]
    action: NotRequired[ActionAmazonOpenSearchServiceOperationsApiOrStr]
    node_id: NotRequired[str]
    status: NotRequired[StatusDomainMaintenanceDetailsOrStr]
    status_message: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
