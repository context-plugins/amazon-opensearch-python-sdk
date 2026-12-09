from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_version_history import PackageVersionHistory, PackageVersionHistoryDict


class GetPackageVersionHistoryResponse(SdkBaseModel):
    package_id: Optional[str] = Field(default=UNSET, alias="PackageID")
    """The unique identifier of the package."""

    package_version_history_list: Optional[list[PackageVersionHistory]] = Field(
        default=UNSET, alias="PackageVersionHistoryList"
    )
    """A list of package versions, along with their creation time and commit message."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class GetPackageVersionHistoryResponseDict(TypedDict):
    package_id: NotRequired[str]
    package_version_history_list: NotRequired[list[PackageVersionHistoryDict]]
    next_token: NotRequired[str]
