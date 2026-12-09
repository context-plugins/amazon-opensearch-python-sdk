from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.schedule_at import ScheduleAtOrStr


class OpensearchServiceSoftwareUpdateStart202111Request(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the domain that you want to update to the latest service software."""

    schedule_at: Optional[ScheduleAtOrStr] = Field(default=UNSET, alias="ScheduleAt")
    """When to start the service software update. NOW - Immediately schedules the update to happen in the current hour
    if there's capacity available. TIMESTAMP - Lets you specify a custom date and time to apply the update. If you
    specify this value, you must also provide a value for DesiredStartTime. OFF_PEAK_WINDOW - Marks the update to be
    picked up during an upcoming off-peak window. There's no guarantee that the update will happen during the next
    immediate window. Depending on capacity, it might happen in subsequent days. Default: NOW if you don't specify a
    value for DesiredStartTime, and TIMESTAM"""

    desired_start_time: Optional[int] = Field(default=UNSET, alias="DesiredStartTime")
    """The Epoch timestamp when you want the service software update to start. You only need to specify this parameter
    if you set ScheduleAt to TIMESTAMP."""


class OpensearchServiceSoftwareUpdateStart202111RequestDict(TypedDict):
    domain_name: str
    schedule_at: NotRequired[ScheduleAtOrStr]
    desired_start_time: NotRequired[int]
