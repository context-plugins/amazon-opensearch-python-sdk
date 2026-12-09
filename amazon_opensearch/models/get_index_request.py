from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetIndexRequest(SdkBaseModel):
    id: str
    """The unique identifier of the collection containing the index."""

    index_name: str = Field(alias="indexName")
    """The name of the index to retrieve information about."""


class GetIndexRequestDict(TypedDict):
    id: str
    index_name: str
