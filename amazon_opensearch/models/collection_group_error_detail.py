from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CollectionGroupErrorDetail(SdkBaseModel):
    id: Optional[str] = UNSET
    """If the request contains collection group IDs, the response includes the IDs provided in the request."""

    name: Optional[str] = UNSET
    """If the request contains collection group names, the response includes the names provided in the request."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A description of the error. For example, The specified Collection Group is not found."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code for the request. For example, NOT_FOUND."""


class CollectionGroupErrorDetailDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    error_message: NotRequired[str]
    error_code: NotRequired[str]
