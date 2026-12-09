from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionAmazonOpenSearchServiceOpenSearchApi(str, Enum):
    """Payment option for the Reserved Instance offering"""

    ALL_UPFRONT = "ALL_UPFRONT"
    PARTIAL_UPFRONT = "PARTIAL_UPFRONT"
    NO_UPFRONT = "NO_UPFRONT"

    __str__ = str.__str__


PaymentOptionAmazonOpenSearchServiceOpenSearchApiOrStr: TypeAlias = Annotated[
    PaymentOptionAmazonOpenSearchServiceOpenSearchApi | str,
    open_enum_validator(PaymentOptionAmazonOpenSearchServiceOpenSearchApi),
]
