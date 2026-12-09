from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operation import OperationOrStr


class UpdatePackageScopeResponse(SdkBaseModel):
    package_id: Optional[str] = Field(default=UNSET, alias="PackageID")
    """ID of the package whose scope was updated."""

    operation: Optional[OperationOrStr] = Field(default=UNSET, alias="Operation")
    """The operation that was performed on the package scope."""

    package_user_list: Optional[list[str]] = Field(default=UNSET, alias="PackageUserList")
    """List of users who have access to the package after the scope update."""


class UpdatePackageScopeResponseDict(TypedDict):
    package_id: NotRequired[str]
    operation: NotRequired[OperationOrStr]
    package_user_list: NotRequired[list[str]]
