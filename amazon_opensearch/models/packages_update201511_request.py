from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_package_source import EsPackageSource, EsPackageSourceDict


class PackagesUpdate201511Request(SdkBaseModel):
    package_id: str = Field(alias="PackageID")
    """Unique identifier for the package."""

    package_source: EsPackageSource = Field(alias="PackageSource")
    package_description: Optional[str] = Field(default=UNSET, alias="PackageDescription")
    """New description of the package."""

    commit_message: Optional[str] = Field(default=UNSET, alias="CommitMessage")
    """An info message for the new version which will be shown as part of GetPackageVersionHistoryResponse."""


class PackagesUpdate201511RequestDict(TypedDict):
    package_id: str
    package_source: EsPackageSourceDict
    package_description: NotRequired[str]
    commit_message: NotRequired[str]
