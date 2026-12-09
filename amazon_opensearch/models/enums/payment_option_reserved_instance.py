from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionReservedInstance(str, Enum):
    """The payment option as defined in the Reserved Instance offering."""

    ALL_UPFRONT = "ALL_UPFRONT"
    PARTIAL_UPFRONT = "PARTIAL_UPFRONT"
    NO_UPFRONT = "NO_UPFRONT"

    __str__ = str.__str__


PaymentOptionReservedInstanceOrStr: TypeAlias = Annotated[
    PaymentOptionReservedInstance | str, open_enum_validator(PaymentOptionReservedInstance)
]
