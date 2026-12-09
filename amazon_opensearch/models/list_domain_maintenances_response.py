from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_maintenance_details import DomainMaintenanceDetails, DomainMaintenanceDetailsDict


class ListDomainMaintenancesResponse(SdkBaseModel):
    domain_maintenances: Optional[list[DomainMaintenanceDetails]] = Field(default=UNSET, alias="DomainMaintenances")
    """A list of the submitted maintenance actions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class ListDomainMaintenancesResponseDict(TypedDict):
    domain_maintenances: NotRequired[list[DomainMaintenanceDetailsDict]]
    next_token: NotRequired[str]
