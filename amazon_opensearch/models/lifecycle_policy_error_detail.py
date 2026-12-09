from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifecyclePolicyErrorDetail(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of lifecycle policy."""

    name: Optional[str] = UNSET
    """The name of the lifecycle policy."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A description of the error. For example, The specified Lifecycle Policy is not found."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code for the request. For example, NOT_FOUND."""


class LifecyclePolicyErrorDetailDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    error_message: NotRequired[str]
    error_code: NotRequired[str]
