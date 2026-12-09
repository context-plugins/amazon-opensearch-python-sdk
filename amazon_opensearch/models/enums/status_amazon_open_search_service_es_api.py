from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonOpenSearchServiceEsApi(str, Enum):
    """The overall status of the domain configuration change."""

    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonOpenSearchServiceEsApiOrStr: TypeAlias = Annotated[
    StatusAmazonOpenSearchServiceEsApi | str, open_enum_validator(StatusAmazonOpenSearchServiceEsApi)
]
