from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpgradeStepStatus(str, Enum):
    """The status of a particular step during an upgrade. The status can take one of the following values: In Progress
    Succeeded Succeeded with Issues Failed"""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    SUCCEEDED_WITH_ISSUES = "SUCCEEDED_WITH_ISSUES"
    FAILED = "FAILED"

    __str__ = str.__str__


UpgradeStepStatusOrStr: TypeAlias = Annotated[UpgradeStepStatus | str, open_enum_validator(UpgradeStepStatus)]
