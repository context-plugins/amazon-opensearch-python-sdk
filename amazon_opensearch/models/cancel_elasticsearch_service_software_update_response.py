from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_service_software_options import EsServiceSoftwareOptions, EsServiceSoftwareOptionsDict


class CancelElasticsearchServiceSoftwareUpdateResponse(SdkBaseModel):
    service_software_options: Optional[EsServiceSoftwareOptions] = Field(default=UNSET, alias="ServiceSoftwareOptions")


class CancelElasticsearchServiceSoftwareUpdateResponseDict(TypedDict):
    service_software_options: NotRequired[EsServiceSoftwareOptionsDict]
