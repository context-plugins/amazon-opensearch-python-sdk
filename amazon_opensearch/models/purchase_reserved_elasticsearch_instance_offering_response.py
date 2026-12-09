from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PurchaseReservedElasticsearchInstanceOfferingResponse(SdkBaseModel):
    reserved_elasticsearch_instance_id: Optional[str] = Field(default=UNSET, alias="ReservedElasticsearchInstanceId")
    """Details of the reserved Elasticsearch instance which was purchased."""

    reservation_name: Optional[str] = Field(default=UNSET, alias="ReservationName")
    """The customer-specified identifier used to track this reservation."""


class PurchaseReservedElasticsearchInstanceOfferingResponseDict(TypedDict):
    reserved_elasticsearch_instance_id: NotRequired[str]
    reservation_name: NotRequired[str]
