from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpgradeStatus(str, Enum):
    """The overall status of the update. The status can take one of the following values: In Progress Succeeded
    Succeeded with Issues Failed"""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    SUCCEEDED_WITH_ISSUES = "SUCCEEDED_WITH_ISSUES"
    FAILED = "FAILED"

    __str__ = str.__str__


UpgradeStatusOrStr: TypeAlias = Annotated[UpgradeStatus | str, open_enum_validator(UpgradeStatus)]
