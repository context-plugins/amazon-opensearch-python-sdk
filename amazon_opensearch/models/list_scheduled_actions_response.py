from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_action import ScheduledAction, ScheduledActionDict


class ListScheduledActionsResponse(SdkBaseModel):
    scheduled_actions: Optional[list[ScheduledAction]] = Field(default=UNSET, alias="ScheduledActions")
    """A list of actions that are scheduled for the domain."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class ListScheduledActionsResponseDict(TypedDict):
    scheduled_actions: NotRequired[list[ScheduledActionDict]]
    next_token: NotRequired[str]
