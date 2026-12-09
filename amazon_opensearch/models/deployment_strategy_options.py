from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.deployment_strategy import DeploymentStrategyOrStr


class DeploymentStrategyOptions(SdkBaseModel):
    deployment_strategy: DeploymentStrategyOrStr = Field(alias="DeploymentStrategy")
    """Specifies the deployment strategy for the domain. Valid values are Default and CapacityOptimized."""


class DeploymentStrategyOptionsDict(TypedDict):
    deployment_strategy: DeploymentStrategyOrStr
