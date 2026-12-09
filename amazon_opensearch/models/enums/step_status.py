from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StepStatus(str, Enum):
    """One of 4 statuses that a step can go through returned as part of the GetUpgradeStatusResponse object. The status
    can take one of the following values: In Progress Succeeded Succeeded with Issues Failed"""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    SUCCEEDED_WITH_ISSUES = "SUCCEEDED_WITH_ISSUES"
    FAILED = "FAILED"

    __str__ = str.__str__


StepStatusOrStr: TypeAlias = Annotated[StepStatus | str, open_enum_validator(StepStatus)]
