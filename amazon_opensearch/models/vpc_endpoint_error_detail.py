from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcEndpointErrorDetail(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the VPC endpoint."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """An error message describing the reason for the failure."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code for the failed request."""


class VpcEndpointErrorDetailDict(TypedDict):
    id: NotRequired[str]
    error_message: NotRequired[str]
    error_code: NotRequired[str]
