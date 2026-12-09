from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpgradeStepUpgradeStepItem(str, Enum):
    """One of three steps that an upgrade or upgrade eligibility check goes through: PreUpgradeCheck Snapshot Upgrade"""

    PRE_UPGRADE_CHECK = "PRE_UPGRADE_CHECK"
    SNAPSHOT = "SNAPSHOT"
    UPGRADE = "UPGRADE"

    __str__ = str.__str__


UpgradeStepUpgradeStepItemOrStr: TypeAlias = Annotated[
    UpgradeStepUpgradeStepItem | str, open_enum_validator(UpgradeStepUpgradeStepItem)
]
