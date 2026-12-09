from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_software_options import ServiceSoftwareOptions, ServiceSoftwareOptionsDict


class StartServiceSoftwareUpdateResponse(SdkBaseModel):
    service_software_options: Optional[ServiceSoftwareOptions] = Field(default=UNSET, alias="ServiceSoftwareOptions")


class StartServiceSoftwareUpdateResponseDict(TypedDict):
    service_software_options: NotRequired[ServiceSoftwareOptionsDict]
