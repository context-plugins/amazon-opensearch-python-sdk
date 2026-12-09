from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_limits import EsLimits, EsLimitsDict


class DescribeElasticsearchInstanceTypeLimitsResponse(SdkBaseModel):
    limits_by_role: Optional[dict[str, EsLimits]] = Field(default=UNSET, alias="LimitsByRole")


class DescribeElasticsearchInstanceTypeLimitsResponseDict(TypedDict):
    limits_by_role: NotRequired[dict[str, EsLimitsDict]]
