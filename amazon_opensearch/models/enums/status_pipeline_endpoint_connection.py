from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPipelineEndpointConnection(str, Enum):
    """The current status of the pipeline endpoint connection."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    CREATE_FAILED = "CREATE_FAILED"
    DELETING = "DELETING"
    REVOKING = "REVOKING"
    REVOKED = "REVOKED"

    __str__ = str.__str__


StatusPipelineEndpointConnectionOrStr: TypeAlias = Annotated[
    StatusPipelineEndpointConnection | str, open_enum_validator(StatusPipelineEndpointConnection)
]
