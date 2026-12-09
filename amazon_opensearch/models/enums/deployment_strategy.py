from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentStrategy(str, Enum):
    """Specifies the deployment strategy for the domain. Valid values are Default and CapacityOptimized."""

    DEFAULT = "Default"
    CAPACITY_OPTIMIZED = "CapacityOptimized"

    __str__ = str.__str__


DeploymentStrategyOrStr: TypeAlias = Annotated[DeploymentStrategy | str, open_enum_validator(DeploymentStrategy)]
