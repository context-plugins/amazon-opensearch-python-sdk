from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class VpcEndpointError(SdkBaseModel):
    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The unique identifier of the endpoint."""

    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="ErrorCode")
    """The code associated with the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """A message describing the error."""


class VpcEndpointErrorDict(TypedDict):
    vpc_endpoint_id: NotRequired[str]
    error_code: NotRequired[ErrorCodeOrStr]
    error_message: NotRequired[str]
