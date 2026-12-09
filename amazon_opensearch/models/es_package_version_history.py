from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EsPackageVersionHistory(SdkBaseModel):
    package_version: Optional[str] = Field(default=UNSET, alias="PackageVersion")
    """Version of the package."""

    commit_message: Optional[str] = Field(default=UNSET, alias="CommitMessage")
    """A message associated with the version."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """Timestamp which tells creation time of the package version."""


class EsPackageVersionHistoryDict(TypedDict):
    package_version: NotRequired[str]
    commit_message: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
