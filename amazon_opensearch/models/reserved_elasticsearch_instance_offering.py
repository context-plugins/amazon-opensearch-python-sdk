from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.elasticsearch_instance_type import ElasticsearchInstanceTypeOrStr
from .enums.payment_option import PaymentOptionOrStr
from .recurring_charge import RecurringCharge, RecurringChargeDict


class ReservedElasticsearchInstanceOffering(SdkBaseModel):
    reserved_elasticsearch_instance_offering_id: Optional[str] = Field(
        default=UNSET, alias="ReservedElasticsearchInstanceOfferingId"
    )
    """The Elasticsearch reserved instance offering identifier."""

    elasticsearch_instance_type: Optional[ElasticsearchInstanceTypeOrStr] = Field(
        default=UNSET, alias="ElasticsearchInstanceType"
    )
    """The Elasticsearch instance type offered by the reserved instance offering."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration, in seconds, for which the offering will reserve the Elasticsearch instance."""

    fixed_price: Optional[float] = Field(default=UNSET, alias="FixedPrice")
    """The upfront fixed charge you will pay to purchase the specific reserved Elasticsearch instance offering."""

    usage_price: Optional[float] = Field(default=UNSET, alias="UsagePrice")
    """The rate you are charged for each hour the domain that is using the offering is running."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code for the reserved Elasticsearch instance offering."""

    payment_option: Optional[PaymentOptionOrStr] = Field(default=UNSET, alias="PaymentOption")
    """Payment option for the reserved Elasticsearch instance offering"""

    recurring_charges: Optional[list[RecurringCharge]] = Field(default=UNSET, alias="RecurringCharges")
    """The charge to your account regardless of whether you are creating any domains using the instance offering."""


class ReservedElasticsearchInstanceOfferingDict(TypedDict):
    reserved_elasticsearch_instance_offering_id: NotRequired[str]
    elasticsearch_instance_type: NotRequired[ElasticsearchInstanceTypeOrStr]
    duration: NotRequired[int]
    fixed_price: NotRequired[float]
    usage_price: NotRequired[float]
    currency_code: NotRequired[str]
    payment_option: NotRequired[PaymentOptionOrStr]
    recurring_charges: NotRequired[list[RecurringChargeDict]]
