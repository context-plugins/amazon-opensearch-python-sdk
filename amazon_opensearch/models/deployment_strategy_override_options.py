from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloned_blue_green_options import ClonedBlueGreenOptions, ClonedBlueGreenOptionsDict


class DeploymentStrategyOverrideOptions(SdkBaseModel):
    deployment_strategy: Literal["ClonedBlueGreen"] = Field(default="ClonedBlueGreen", alias="DeploymentStrategy")
    """The deployment strategy to use for this operation. The only valid value is ClonedBlueGreen, which creates a
    cloned cluster on the target version next to the primary cluster so that you can validate it and shift traffic to it
    before you cut over."""

    cloned_blue_green_options: Optional[ClonedBlueGreenOptions] = Field(default=UNSET, alias="ClonedBlueGreenOptions")


class DeploymentStrategyOverrideOptionsDict(TypedDict):
    deployment_strategy: Literal["ClonedBlueGreen"]
    cloned_blue_green_options: NotRequired[ClonedBlueGreenOptionsDict]
