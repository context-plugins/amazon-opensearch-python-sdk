from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PackageVendingOptions(SdkBaseModel):
    vending_enabled: bool = Field(alias="VendingEnabled")
    """Indicates whether the package vending feature is enabled, allowing the package to be used by other users."""


class PackageVendingOptionsDict(TypedDict):
    vending_enabled: bool
