from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpgradeStep(str, Enum):
    """Represents one of 3 steps that an Upgrade or Upgrade Eligibility Check does through: PreUpgradeCheck Snapshot
    Upgrade"""

    PRE_UPGRADE_CHECK = "PRE_UPGRADE_CHECK"
    SNAPSHOT = "SNAPSHOT"
    UPGRADE = "UPGRADE"

    __str__ = str.__str__


UpgradeStepOrStr: TypeAlias = Annotated[UpgradeStep | str, open_enum_validator(UpgradeStep)]
