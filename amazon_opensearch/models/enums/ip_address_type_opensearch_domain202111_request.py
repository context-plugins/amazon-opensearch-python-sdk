from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeOpensearchDomain202111Request(str, Enum):
    """Specify either dual stack or IPv4 as your IP address type. Dual stack allows you to share domain resources across
    IPv4 and IPv6 address types, and is the recommended option. If you set your IP address type to dual stack, you can't
    change your address type later."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"

    __str__ = str.__str__


IpAddressTypeOpensearchDomain202111RequestOrStr: TypeAlias = Annotated[
    IpAddressTypeOpensearchDomain202111Request | str, open_enum_validator(IpAddressTypeOpensearchDomain202111Request)
]
