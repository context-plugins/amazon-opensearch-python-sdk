from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DryRunMode(str, Enum):
    """The type of dry run to perform. Basic only returns the type of deployment (blue/green or dynamic) that the update
    will cause. Verbose runs an additional check to validate the changes you're making. For more information, see
    Validating a domain update."""

    BASIC = "Basic"
    VERBOSE = "Verbose"

    __str__ = str.__str__


DryRunModeOrStr: TypeAlias = Annotated[DryRunMode | str, open_enum_validator(DryRunMode)]
