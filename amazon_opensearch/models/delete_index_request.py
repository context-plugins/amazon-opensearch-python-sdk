from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteIndexRequest(SdkBaseModel):
    id: str
    """The unique identifier of the collection containing the index to delete."""

    index_name: str = Field(alias="indexName")
    """The name of the index to delete."""


class DeleteIndexRequestDict(TypedDict):
    id: str
    index_name: str
