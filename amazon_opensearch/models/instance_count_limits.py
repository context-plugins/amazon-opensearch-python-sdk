from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceCountLimits(SdkBaseModel):
    minimum_instance_count: Optional[int] = Field(default=UNSET, alias="MinimumInstanceCount")
    """The maximum allowed number of instances."""

    maximum_instance_count: Optional[int] = Field(default=UNSET, alias="MaximumInstanceCount")
    """The minimum allowed number of instances."""


class InstanceCountLimitsDict(TypedDict):
    minimum_instance_count: NotRequired[int]
    maximum_instance_count: NotRequired[int]
