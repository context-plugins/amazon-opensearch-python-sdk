from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cutover_request_options import CutoverRequestOptions, CutoverRequestOptionsDict
from .retention_options import RetentionOptions, RetentionOptionsDict
from .traffic_split_request_options import TrafficSplitRequestOptions, TrafficSplitRequestOptionsDict


class OpensearchDomainClone202111Request(SdkBaseModel):
    traffic_split_options: Optional[TrafficSplitRequestOptions] = Field(default=UNSET, alias="TrafficSplitOptions")
    cutover_options: Optional[CutoverRequestOptions] = Field(default=UNSET, alias="CutoverOptions")
    retention_options: Optional[RetentionOptions] = Field(default=UNSET, alias="RetentionOptions")
    """Exactly one member is set."""


class OpensearchDomainClone202111RequestDict(TypedDict):
    traffic_split_options: NotRequired[TrafficSplitRequestOptionsDict]
    cutover_options: NotRequired[CutoverRequestOptionsDict]
    retention_options: NotRequired[RetentionOptionsDict]
