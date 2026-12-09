from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchGetVpcEndpoint(str, Enum):
    OPEN_SEARCH_SERVERLESS_BATCH_GET_VPC_ENDPOINT = "OpenSearchServerless.BatchGetVpcEndpoint"

    __str__ = str.__str__


XAmzTargetBatchGetVpcEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetBatchGetVpcEndpoint | str, open_enum_validator(XAmzTargetBatchGetVpcEndpoint)
]
