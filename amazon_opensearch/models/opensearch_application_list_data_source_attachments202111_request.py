from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpensearchApplicationListDataSourceAttachments202111Request(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token from a previous call to retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page. The default is 50."""


class OpensearchApplicationListDataSourceAttachments202111RequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
