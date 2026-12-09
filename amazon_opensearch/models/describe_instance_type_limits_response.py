from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .limits import Limits, LimitsDict


class DescribeInstanceTypeLimitsResponse(SdkBaseModel):
    limits_by_role: Optional[dict[str, Limits]] = Field(default=UNSET, alias="LimitsByRole")
    """Map that contains all applicable instance type limits.data refers to data nodes.master refers to dedicated master
    nodes."""


class DescribeInstanceTypeLimitsResponseDict(TypedDict):
    limits_by_role: NotRequired[dict[str, LimitsDict]]
