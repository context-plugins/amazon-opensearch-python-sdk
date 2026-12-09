from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_type import ActionTypeOrStr
from .enums.severity_amazon_open_search_service_es_api import SeverityAmazonOpenSearchServiceEsApiOrStr


class ScheduledAutoTuneDetails(SdkBaseModel):
    date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Date")
    """The date and time when the Auto-Tune action is scheduled for the domain."""

    action_type: Optional[ActionTypeOrStr] = Field(default=UNSET, alias="ActionType")
    """The type of Auto-Tune action."""

    action: Optional[str] = Field(default=UNSET, alias="Action")
    """A description of the Auto-Tune action."""

    severity: Optional[SeverityAmazonOpenSearchServiceEsApiOrStr] = Field(default=UNSET, alias="Severity")
    """The severity of the Auto-Tune action. Valid values are LOW, MEDIUM, and HIGH."""


class ScheduledAutoTuneDetailsDict(TypedDict):
    date: NotRequired[RFC3339DateTime]
    action_type: NotRequired[ActionTypeOrStr]
    action: NotRequired[str]
    severity: NotRequired[SeverityAmazonOpenSearchServiceEsApiOrStr]
