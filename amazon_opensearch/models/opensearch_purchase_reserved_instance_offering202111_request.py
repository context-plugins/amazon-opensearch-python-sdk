from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpensearchPurchaseReservedInstanceOffering202111Request(SdkBaseModel):
    reserved_instance_offering_id: str = Field(alias="ReservedInstanceOfferingId")
    """The ID of the Reserved Instance offering to purchase."""

    reservation_name: str = Field(alias="ReservationName")
    """A customer-specified identifier to track this reservation."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of OpenSearch instances to reserve."""


class OpensearchPurchaseReservedInstanceOffering202111RequestDict(TypedDict):
    reserved_instance_offering_id: str
    reservation_name: str
    instance_count: NotRequired[int]
