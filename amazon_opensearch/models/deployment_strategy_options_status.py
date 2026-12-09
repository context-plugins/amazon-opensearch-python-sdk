from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .deployment_strategy_options import DeploymentStrategyOptions, DeploymentStrategyOptionsDict
from .option_status import OptionStatus, OptionStatusDict


class DeploymentStrategyOptionsStatus(SdkBaseModel):
    options: DeploymentStrategyOptions = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class DeploymentStrategyOptionsStatusDict(TypedDict):
    options: DeploymentStrategyOptionsDict
    status: OptionStatusDict
