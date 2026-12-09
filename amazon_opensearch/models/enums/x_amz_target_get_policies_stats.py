from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPoliciesStats(str, Enum):
    OPEN_SEARCH_SERVERLESS_GET_POLICIES_STATS = "OpenSearchServerless.GetPoliciesStats"

    __str__ = str.__str__


XAmzTargetGetPoliciesStatsOrStr: TypeAlias = Annotated[
    XAmzTargetGetPoliciesStats | str, open_enum_validator(XAmzTargetGetPoliciesStats)
]
