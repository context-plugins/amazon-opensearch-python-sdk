from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpgradeStepGetUpgradeStatusResponse(str, Enum):
    """One of three steps that an upgrade or upgrade eligibility check goes through."""

    PRE_UPGRADE_CHECK = "PRE_UPGRADE_CHECK"
    SNAPSHOT = "SNAPSHOT"
    UPGRADE = "UPGRADE"

    __str__ = str.__str__


UpgradeStepGetUpgradeStatusResponseOrStr: TypeAlias = Annotated[
    UpgradeStepGetUpgradeStatusResponse | str, open_enum_validator(UpgradeStepGetUpgradeStatusResponse)
]
