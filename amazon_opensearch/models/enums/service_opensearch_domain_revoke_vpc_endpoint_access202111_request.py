from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceOpensearchDomainRevokeVpcEndpointAccess202111Request(str, Enum):
    """The service SP to revoke access from."""

    APPLICATION_OPENSEARCHSERVICE_AMAZONAWS_COM = "application.opensearchservice.amazonaws.com"

    __str__ = str.__str__


ServiceOpensearchDomainRevokeVpcEndpointAccess202111RequestOrStr: TypeAlias = Annotated[
    ServiceOpensearchDomainRevokeVpcEndpointAccess202111Request | str,
    open_enum_validator(ServiceOpensearchDomainRevokeVpcEndpointAccess202111Request),
]
