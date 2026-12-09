from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionReservedElasticsearchInstance(str, Enum):
    """The payment option as defined in the reserved Elasticsearch instance offering."""

    ALL_UPFRONT = "ALL_UPFRONT"
    PARTIAL_UPFRONT = "PARTIAL_UPFRONT"
    NO_UPFRONT = "NO_UPFRONT"

    __str__ = str.__str__


PaymentOptionReservedElasticsearchInstanceOrStr: TypeAlias = Annotated[
    PaymentOptionReservedElasticsearchInstance | str, open_enum_validator(PaymentOptionReservedElasticsearchInstance)
]
