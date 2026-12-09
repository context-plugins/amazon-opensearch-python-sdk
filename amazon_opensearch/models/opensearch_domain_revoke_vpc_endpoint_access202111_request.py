from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.service_opensearch_domain_revoke_vpc_endpoint_access202111_request import (
    ServiceOpensearchDomainRevokeVpcEndpointAccess202111RequestOrStr,
)
from .service_options import ServiceOptions, ServiceOptionsDict


class OpensearchDomainRevokeVpcEndpointAccess202111Request(SdkBaseModel):
    account: Optional[str] = Field(default=UNSET, alias="Account")
    """The account ID to revoke access from."""

    service: Optional[ServiceOpensearchDomainRevokeVpcEndpointAccess202111RequestOrStr] = Field(
        default=UNSET, alias="Service"
    )
    """The service SP to revoke access from."""

    service_options: Optional[ServiceOptions] = Field(default=UNSET, alias="ServiceOptions")


class OpensearchDomainRevokeVpcEndpointAccess202111RequestDict(TypedDict):
    account: NotRequired[str]
    service: NotRequired[ServiceOpensearchDomainRevokeVpcEndpointAccess202111RequestOrStr]
    service_options: NotRequired[ServiceOptionsDict]
