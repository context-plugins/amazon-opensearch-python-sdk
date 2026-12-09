from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressType(str, Enum):
    """Specify either dual stack or IPv4 as your IP address type. Dual stack allows you to share domain resources across
    IPv4 and IPv6 address types, and is the recommended option. If your IP address type is currently set to dual stack,
    you can't change it."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"

    __str__ = str.__str__


IpAddressTypeOrStr: TypeAlias = Annotated[IpAddressType | str, open_enum_validator(IpAddressType)]
