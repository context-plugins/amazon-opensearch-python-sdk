from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartDomainMaintenanceResponse(SdkBaseModel):
    maintenance_id: Optional[str] = Field(default=UNSET, alias="MaintenanceId")
    """The request ID of requested action."""


class StartDomainMaintenanceResponseDict(TypedDict):
    maintenance_id: NotRequired[str]
