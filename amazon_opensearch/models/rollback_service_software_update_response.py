from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rollback_service_software_options import RollbackServiceSoftwareOptions, RollbackServiceSoftwareOptionsDict


class RollbackServiceSoftwareUpdateResponse(SdkBaseModel):
    rollback_service_software_options: Optional[RollbackServiceSoftwareOptions] = Field(
        default=UNSET, alias="RollbackServiceSoftwareOptions"
    )


class RollbackServiceSoftwareUpdateResponseDict(TypedDict):
    rollback_service_software_options: NotRequired[RollbackServiceSoftwareOptionsDict]
