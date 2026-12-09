from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service import ServiceOrStr
from .service_options import ServiceOptions, ServiceOptionsDict


class OpensearchDomainAuthorizeVpcEndpointAccess202111Request(SdkBaseModel):
    account: Optional[str] = Field(default=UNSET, alias="Account")
    """The Amazon Web Services account ID to grant access to."""

    service: Optional[ServiceOrStr] = Field(default=UNSET, alias="Service")
    """The Amazon Web Services service SP to grant access to."""

    service_options: Optional[ServiceOptions] = Field(default=UNSET, alias="ServiceOptions")


class OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict(TypedDict):
    account: NotRequired[str]
    service: NotRequired[ServiceOrStr]
    service_options: NotRequired[ServiceOptionsDict]
