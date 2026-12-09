from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListVersionsResponse(SdkBaseModel):
    versions: Optional[list[str]] = Field(default=UNSET, alias="Versions")
    """A list of all versions of OpenSearch and Elasticsearch that Amazon OpenSearch Service supports."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """When nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Send the request again using the returned token to retrieve the next page."""


class ListVersionsResponseDict(TypedDict):
    versions: NotRequired[list[str]]
    next_token: NotRequired[str]
