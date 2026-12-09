from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcEndpointManagement(str, Enum):
    """Defines whether you or Amazon OpenSearch Ingestion service create and manage the VPC endpoint configured for the
    pipeline."""

    CUSTOMER = "CUSTOMER"
    SERVICE = "SERVICE"

    __str__ = str.__str__


VpcEndpointManagementOrStr: TypeAlias = Annotated[
    VpcEndpointManagement | str, open_enum_validator(VpcEndpointManagement)
]
