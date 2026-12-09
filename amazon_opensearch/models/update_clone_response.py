from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cutover_options import CutoverOptions, CutoverOptionsDict
from .retention_options import RetentionOptions, RetentionOptionsDict
from .traffic_split_options import TrafficSplitOptions, TrafficSplitOptionsDict


class UpdateCloneResponse(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the domain."""

    change_id: str = Field(alias="ChangeId")
    """The unique identifier of the configuration change. Use it with DescribeDomainChangeProgress to track the
    change."""

    cutover_options: Optional[CutoverOptions] = Field(default=UNSET, alias="CutoverOptions")
    traffic_split_options: Optional[TrafficSplitOptions] = Field(default=UNSET, alias="TrafficSplitOptions")
    retention_options: Optional[RetentionOptions] = Field(default=UNSET, alias="RetentionOptions")
    """Exactly one member is set."""


class UpdateCloneResponseDict(TypedDict):
    domain_name: str
    change_id: str
    cutover_options: NotRequired[CutoverOptionsDict]
    traffic_split_options: NotRequired[TrafficSplitOptionsDict]
    retention_options: NotRequired[RetentionOptionsDict]
