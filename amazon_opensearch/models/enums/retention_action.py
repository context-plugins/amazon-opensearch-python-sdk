from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RetentionAction(str, Enum):
    """Ends the retention period now. Valid only after cutover completes."""

    ROLLBACK_TO_PRIMARY_CLUSTER = "RollbackToPrimaryCluster"
    DELETE_PRIMARY_CLUSTER = "DeletePrimaryCluster"

    __str__ = str.__str__


RetentionActionOrStr: TypeAlias = Annotated[RetentionAction | str, open_enum_validator(RetentionAction)]
