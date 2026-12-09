from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceName(str, Enum):
    """The name of the service for which a VPC endpoint was created."""

    OPENSEARCH_SERVERLESS = "OPENSEARCH_SERVERLESS"

    __str__ = str.__str__


ServiceNameOrStr: TypeAlias = Annotated[ServiceName | str, open_enum_validator(ServiceName)]
