from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_type_reserved_instance import InstanceTypeReservedInstanceOrStr
from .enums.payment_option_reserved_instance import PaymentOptionReservedInstanceOrStr
from .recurring_charge import RecurringCharge, RecurringChargeDict


class ReservedInstance(SdkBaseModel):
    reservation_name: Optional[str] = Field(default=UNSET, alias="ReservationName")
    """The customer-specified identifier to track this reservation."""

    reserved_instance_id: Optional[str] = Field(default=UNSET, alias="ReservedInstanceId")
    """The unique identifier for the reservation."""

    billing_subscription_id: Optional[int] = Field(default=UNSET, alias="BillingSubscriptionId")
    """The unique identifier of the billing subscription."""

    reserved_instance_offering_id: Optional[str] = Field(default=UNSET, alias="ReservedInstanceOfferingId")
    """The unique identifier of the Reserved Instance offering."""

    instance_type: Optional[InstanceTypeReservedInstanceOrStr] = Field(default=UNSET, alias="InstanceType")
    """The OpenSearch instance type offered by theReserved Instance offering."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time when the reservation was purchased."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration, in seconds, for which the OpenSearch instance is reserved."""

    fixed_price: Optional[float] = Field(default=UNSET, alias="FixedPrice")
    """The upfront fixed charge you will paid to purchase the specific Reserved Instance offering."""

    usage_price: Optional[float] = Field(default=UNSET, alias="UsagePrice")
    """The hourly rate at which you're charged for the domain using this Reserved Instance."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code for the offering."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of OpenSearch instances that have been reserved."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state of the Reserved Instance."""

    payment_option: Optional[PaymentOptionReservedInstanceOrStr] = Field(default=UNSET, alias="PaymentOption")
    """The payment option as defined in the Reserved Instance offering."""

    recurring_charges: Optional[list[RecurringCharge]] = Field(default=UNSET, alias="RecurringCharges")
    """The recurring charge to your account, regardless of whether you create any domains using the Reserved Instance
    offering."""


class ReservedInstanceDict(TypedDict):
    reservation_name: NotRequired[str]
    reserved_instance_id: NotRequired[str]
    billing_subscription_id: NotRequired[int]
    reserved_instance_offering_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeReservedInstanceOrStr]
    start_time: NotRequired[RFC3339DateTime]
    duration: NotRequired[int]
    fixed_price: NotRequired[float]
    usage_price: NotRequired[float]
    currency_code: NotRequired[str]
    instance_count: NotRequired[int]
    state: NotRequired[str]
    payment_option: NotRequired[PaymentOptionReservedInstanceOrStr]
    recurring_charges: NotRequired[list[RecurringChargeDict]]
