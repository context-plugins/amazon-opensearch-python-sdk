from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.elasticsearch_instance_type import ElasticsearchInstanceTypeOrStr
from .enums.payment_option_reserved_elasticsearch_instance import PaymentOptionReservedElasticsearchInstanceOrStr
from .recurring_charge import RecurringCharge, RecurringChargeDict


class ReservedElasticsearchInstance(SdkBaseModel):
    reservation_name: Optional[str] = Field(default=UNSET, alias="ReservationName")
    """The customer-specified identifier to track this reservation."""

    reserved_elasticsearch_instance_id: Optional[str] = Field(default=UNSET, alias="ReservedElasticsearchInstanceId")
    """The unique identifier for the reservation."""

    reserved_elasticsearch_instance_offering_id: Optional[str] = Field(
        default=UNSET, alias="ReservedElasticsearchInstanceOfferingId"
    )
    """The offering identifier."""

    elasticsearch_instance_type: Optional[ElasticsearchInstanceTypeOrStr] = Field(
        default=UNSET, alias="ElasticsearchInstanceType"
    )
    """The Elasticsearch instance type offered by the reserved instance offering."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time the reservation started."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration, in seconds, for which the Elasticsearch instance is reserved."""

    fixed_price: Optional[float] = Field(default=UNSET, alias="FixedPrice")
    """The upfront fixed charge you will paid to purchase the specific reserved Elasticsearch instance offering."""

    usage_price: Optional[float] = Field(default=UNSET, alias="UsagePrice")
    """The rate you are charged for each hour for the domain that is using this reserved instance."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code for the reserved Elasticsearch instance offering."""

    elasticsearch_instance_count: Optional[int] = Field(default=UNSET, alias="ElasticsearchInstanceCount")
    """The number of Elasticsearch instances that have been reserved."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state of the reserved Elasticsearch instance."""

    payment_option: Optional[PaymentOptionReservedElasticsearchInstanceOrStr] = Field(
        default=UNSET, alias="PaymentOption"
    )
    """The payment option as defined in the reserved Elasticsearch instance offering."""

    recurring_charges: Optional[list[RecurringCharge]] = Field(default=UNSET, alias="RecurringCharges")
    """The charge to your account regardless of whether you are creating any domains using the instance offering."""


class ReservedElasticsearchInstanceDict(TypedDict):
    reservation_name: NotRequired[str]
    reserved_elasticsearch_instance_id: NotRequired[str]
    reserved_elasticsearch_instance_offering_id: NotRequired[str]
    elasticsearch_instance_type: NotRequired[ElasticsearchInstanceTypeOrStr]
    start_time: NotRequired[RFC3339DateTime]
    duration: NotRequired[int]
    fixed_price: NotRequired[float]
    usage_price: NotRequired[float]
    currency_code: NotRequired[str]
    elasticsearch_instance_count: NotRequired[int]
    state: NotRequired[str]
    payment_option: NotRequired[PaymentOptionReservedElasticsearchInstanceOrStr]
    recurring_charges: NotRequired[list[RecurringChargeDict]]
