from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOption(str, Enum):
    """Payment option for the reserved Elasticsearch instance offering"""

    ALL_UPFRONT = "ALL_UPFRONT"
    PARTIAL_UPFRONT = "PARTIAL_UPFRONT"
    NO_UPFRONT = "NO_UPFRONT"

    __str__ = str.__str__


PaymentOptionOrStr: TypeAlias = Annotated[PaymentOption | str, open_enum_validator(PaymentOption)]
