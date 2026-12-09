from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonOpenSearchServiceOsisApi(str, Enum):
    """The overall status of the pipeline configuration change."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonOpenSearchServiceOsisApiOrStr: TypeAlias = Annotated[
    StatusAmazonOpenSearchServiceOsisApi | str, open_enum_validator(StatusAmazonOpenSearchServiceOsisApi)
]
