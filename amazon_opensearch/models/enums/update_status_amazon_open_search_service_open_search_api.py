from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateStatusAmazonOpenSearchServiceOpenSearchApi(str, Enum):
    """The status of your service software update."""

    PENDING_UPDATE = "PENDING_UPDATE"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    NOT_ELIGIBLE = "NOT_ELIGIBLE"
    ELIGIBLE = "ELIGIBLE"

    __str__ = str.__str__


UpdateStatusAmazonOpenSearchServiceOpenSearchApiOrStr: TypeAlias = Annotated[
    UpdateStatusAmazonOpenSearchServiceOpenSearchApi | str,
    open_enum_validator(UpdateStatusAmazonOpenSearchServiceOpenSearchApi),
]
