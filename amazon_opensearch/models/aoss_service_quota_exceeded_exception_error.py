from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AossServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    """Description of the error."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """Identifier of the resource affected."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """Type of the resource affected."""

    service_code: str = Field(alias="serviceCode")
    """Service Quotas requirement to identify originating service."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """Service Quotas requirement to identify originating quota."""


class AossServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    service_code: str
    quota_code: NotRequired[str]
