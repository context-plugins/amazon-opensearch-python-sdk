from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StepStatusGetUpgradeStatusResponse(str, Enum):
    """The status of the current step that an upgrade is on."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    SUCCEEDED_WITH_ISSUES = "SUCCEEDED_WITH_ISSUES"
    FAILED = "FAILED"

    __str__ = str.__str__


StepStatusGetUpgradeStatusResponseOrStr: TypeAlias = Annotated[
    StepStatusGetUpgradeStatusResponse | str, open_enum_validator(StepStatusGetUpgradeStatusResponse)
]
