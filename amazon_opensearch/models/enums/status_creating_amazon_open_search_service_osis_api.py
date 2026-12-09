from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreatingAmazonOpenSearchServiceOsisApi(str, Enum):
    """The current status of the pipeline endpoint."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    CREATE_FAILED = "CREATE_FAILED"
    DELETING = "DELETING"
    REVOKING = "REVOKING"
    REVOKED = "REVOKED"

    __str__ = str.__str__


StatusCreatingAmazonOpenSearchServiceOsisApiOrStr: TypeAlias = Annotated[
    StatusCreatingAmazonOpenSearchServiceOsisApi | str,
    open_enum_validator(StatusCreatingAmazonOpenSearchServiceOsisApi),
]
