from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PurchaseReservedInstanceOfferingResponse(SdkBaseModel):
    reserved_instance_id: Optional[str] = Field(default=UNSET, alias="ReservedInstanceId")
    """The ID of the Reserved Instance offering that was purchased."""

    reservation_name: Optional[str] = Field(default=UNSET, alias="ReservationName")
    """The customer-specified identifier used to track this reservation."""


class PurchaseReservedInstanceOfferingResponseDict(TypedDict):
    reserved_instance_id: NotRequired[str]
    reservation_name: NotRequired[str]
