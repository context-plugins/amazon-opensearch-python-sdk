from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.operation_packages_update_scope202111_request import OperationPackagesUpdateScope202111RequestOrStr


class PackagesUpdateScope202111Request(SdkBaseModel):
    package_id: str = Field(alias="PackageID")
    """ID of the package whose scope is being updated."""

    operation: OperationPackagesUpdateScope202111RequestOrStr = Field(alias="Operation")
    """The operation to perform on the package scope (e.g., add/remove/override users)."""

    package_user_list: list[str] = Field(alias="PackageUserList")
    """List of users to be added or removed from the package scope."""


class PackagesUpdateScope202111RequestDict(TypedDict):
    package_id: str
    operation: OperationPackagesUpdateScope202111RequestOrStr
    package_user_list: list[str]
