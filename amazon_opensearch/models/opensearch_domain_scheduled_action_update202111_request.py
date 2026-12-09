from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_type_amazon_open_search_service_operations_api import (
    ActionTypeAmazonOpenSearchServiceOperationsApiOrStr,
)
from .enums.schedule_at_amazon_open_search_service_operations_api import (
    ScheduleAtAmazonOpenSearchServiceOperationsApiOrStr,
)


class OpensearchDomainScheduledActionUpdate202111Request(SdkBaseModel):
    action_id: str = Field(alias="ActionID")
    """The unique identifier of the action to reschedule. To retrieve this ID, send a ListScheduledActions request."""

    action_type: ActionTypeAmazonOpenSearchServiceOperationsApiOrStr = Field(alias="ActionType")
    """The type of action to reschedule. Can be one of SERVICE_SOFTWARE_UPDATE, JVM_HEAP_SIZE_TUNING, or
    JVM_YOUNG_GEN_TUNING. To retrieve this value, send a ListScheduledActions request."""

    schedule_at: ScheduleAtAmazonOpenSearchServiceOperationsApiOrStr = Field(alias="ScheduleAt")
    """When to schedule the action. NOW - Immediately schedules the update to happen in the current hour if there's
    capacity available. TIMESTAMP - Lets you specify a custom date and time to apply the update. If you specify this
    value, you must also provide a value for DesiredStartTime. OFF_PEAK_WINDOW - Marks the action to be picked up during
    an upcoming off-peak window. There's no guarantee that the change will be implemented during the next immediate
    window. Depending on capacity, it might happen in subsequent days."""

    desired_start_time: Optional[int] = Field(default=UNSET, alias="DesiredStartTime")
    """The time to implement the change, in Coordinated Universal Time (UTC). Only specify this parameter if you set
    ScheduleAt to TIMESTAMP."""


class OpensearchDomainScheduledActionUpdate202111RequestDict(TypedDict):
    action_id: str
    action_type: ActionTypeAmazonOpenSearchServiceOperationsApiOrStr
    schedule_at: ScheduleAtAmazonOpenSearchServiceOperationsApiOrStr
    desired_start_time: NotRequired[int]
