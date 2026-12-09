from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainState(str, Enum):
    """The current state of the domain. Processing - The domain has updates in progress. Active - Requested changes have
    been processed and deployed to the domain."""

    ACTIVE = "Active"
    PROCESSING = "Processing"
    NOT_AVAILABLE = "NotAvailable"

    __str__ = str.__str__


DomainStateOrStr: TypeAlias = Annotated[DomainState | str, open_enum_validator(DomainState)]
