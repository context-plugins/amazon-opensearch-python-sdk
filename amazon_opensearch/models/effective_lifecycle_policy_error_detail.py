from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EffectiveLifecyclePolicyErrorDetail(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of lifecycle policy."""

    resource: Optional[str] = UNSET
    """The name of OpenSearch Serverless index resource."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A description of the error. For example, The specified Index resource is not found."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code for the request."""


class EffectiveLifecyclePolicyErrorDetailDict(TypedDict):
    type_: NotRequired[str]
    resource: NotRequired[str]
    error_message: NotRequired[str]
    error_code: NotRequired[str]
