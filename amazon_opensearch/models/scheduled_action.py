from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scheduled_by import ScheduledByOrStr
from .enums.severity_scheduled_action import SeverityScheduledActionOrStr
from .enums.status_scheduled_action import StatusScheduledActionOrStr
from .enums.type_scheduled_action import TypeScheduledActionOrStr


class ScheduledAction(SdkBaseModel):
    id: str = Field(alias="Id")
    """The unique identifier of the scheduled action."""

    type_: TypeScheduledActionOrStr = Field(alias="Type")
    """The type of action that will be taken on the domain."""

    severity: SeverityScheduledActionOrStr = Field(alias="Severity")
    """The severity of the action."""

    scheduled_time: int = Field(alias="ScheduledTime")
    """The time when the change is scheduled to happen."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the action to be taken."""

    scheduled_by: Optional[ScheduledByOrStr] = Field(default=UNSET, alias="ScheduledBy")
    """Whether the action was scheduled manually (CUSTOMER, or by OpenSearch Service automatically (SYSTEM)."""

    status: Optional[StatusScheduledActionOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the scheduled action."""

    mandatory: Optional[bool] = Field(default=UNSET, alias="Mandatory")
    """Whether the action is required or optional."""

    cancellable: Optional[bool] = Field(default=UNSET, alias="Cancellable")
    """Whether or not the scheduled action is cancellable."""


class ScheduledActionDict(TypedDict):
    id: str
    type_: TypeScheduledActionOrStr
    severity: SeverityScheduledActionOrStr
    scheduled_time: int
    description: NotRequired[str]
    scheduled_by: NotRequired[ScheduledByOrStr]
    status: NotRequired[StatusScheduledActionOrStr]
    mandatory: NotRequired[bool]
    cancellable: NotRequired[bool]
