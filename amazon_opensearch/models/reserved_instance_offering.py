from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_type_reserved_instance_offering import InstanceTypeReservedInstanceOfferingOrStr
from .enums.payment_option_amazon_open_search_service_open_search_api import (
    PaymentOptionAmazonOpenSearchServiceOpenSearchApiOrStr,
)
from .recurring_charge import RecurringCharge, RecurringChargeDict


class ReservedInstanceOffering(SdkBaseModel):
    reserved_instance_offering_id: Optional[str] = Field(default=UNSET, alias="ReservedInstanceOfferingId")
    """The unique identifier of the Reserved Instance offering."""

    instance_type: Optional[InstanceTypeReservedInstanceOfferingOrStr] = Field(default=UNSET, alias="InstanceType")
    """The OpenSearch instance type offered by the Reserved Instance offering."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration, in seconds, for which the offering will reserve the OpenSearch instance."""

    fixed_price: Optional[float] = Field(default=UNSET, alias="FixedPrice")
    """The upfront fixed charge you will pay to purchase the specific Reserved Instance offering."""

    usage_price: Optional[float] = Field(default=UNSET, alias="UsagePrice")
    """The hourly rate at which you're charged for the domain using this Reserved Instance."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code for the Reserved Instance offering."""

    payment_option: Optional[PaymentOptionAmazonOpenSearchServiceOpenSearchApiOrStr] = Field(
        default=UNSET, alias="PaymentOption"
    )
    """Payment option for the Reserved Instance offering"""

    recurring_charges: Optional[list[RecurringCharge]] = Field(default=UNSET, alias="RecurringCharges")
    """The recurring charge to your account, regardless of whether you creates any domains using the offering."""


class ReservedInstanceOfferingDict(TypedDict):
    reserved_instance_offering_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeReservedInstanceOfferingOrStr]
    duration: NotRequired[int]
    fixed_price: NotRequired[float]
    usage_price: NotRequired[float]
    currency_code: NotRequired[str]
    payment_option: NotRequired[PaymentOptionAmazonOpenSearchServiceOpenSearchApiOrStr]
    recurring_charges: NotRequired[list[RecurringChargeDict]]
