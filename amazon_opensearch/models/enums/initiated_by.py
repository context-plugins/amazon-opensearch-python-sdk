from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InitiatedBy(str, Enum):
    """The IAM principal who initiated the configuration change."""

    CUSTOMER = "CUSTOMER"
    SERVICE = "SERVICE"

    __str__ = str.__str__


InitiatedByOrStr: TypeAlias = Annotated[InitiatedBy | str, open_enum_validator(InitiatedBy)]
