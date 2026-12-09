from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_package_version_history import EsPackageVersionHistory, EsPackageVersionHistoryDict


class EsGetPackageVersionHistoryResponse(SdkBaseModel):
    package_id: Optional[str] = Field(default=UNSET, alias="PackageID")
    package_version_history_list: Optional[list[EsPackageVersionHistory]] = Field(
        default=UNSET, alias="PackageVersionHistoryList"
    )
    """List of PackageVersionHistory objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")


class EsGetPackageVersionHistoryResponseDict(TypedDict):
    package_id: NotRequired[str]
    package_version_history_list: NotRequired[list[EsPackageVersionHistoryDict]]
    next_token: NotRequired[str]
