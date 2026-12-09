from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAccessPolicy(str, Enum):
    OPEN_SEARCH_SERVERLESS_UPDATE_ACCESS_POLICY = "OpenSearchServerless.UpdateAccessPolicy"

    __str__ = str.__str__


XAmzTargetUpdateAccessPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAccessPolicy | str, open_enum_validator(XAmzTargetUpdateAccessPolicy)
]
