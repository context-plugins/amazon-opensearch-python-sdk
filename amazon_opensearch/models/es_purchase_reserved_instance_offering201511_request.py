from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsPurchaseReservedInstanceOffering201511Request(SdkBaseModel):
    reserved_elasticsearch_instance_offering_id: str = Field(alias="ReservedElasticsearchInstanceOfferingId")
    """The ID of the reserved Elasticsearch instance offering to purchase."""

    reservation_name: str = Field(alias="ReservationName")
    """A customer-specified identifier to track this reservation."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of Elasticsearch instances to reserve."""


class EsPurchaseReservedInstanceOffering201511RequestDict(TypedDict):
    reserved_elasticsearch_instance_offering_id: str
    reservation_name: str
    instance_count: NotRequired[int]
