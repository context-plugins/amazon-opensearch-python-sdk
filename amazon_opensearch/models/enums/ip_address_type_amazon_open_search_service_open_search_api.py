from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeAmazonOpenSearchServiceOpenSearchApi(str, Enum):
    """The type of IP addresses supported by the endpoint for the domain."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"

    __str__ = str.__str__


IpAddressTypeAmazonOpenSearchServiceOpenSearchApiOrStr: TypeAlias = Annotated[
    IpAddressTypeAmazonOpenSearchServiceOpenSearchApi | str,
    open_enum_validator(IpAddressTypeAmazonOpenSearchServiceOpenSearchApi),
]
