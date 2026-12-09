from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateIndexRequest(SdkBaseModel):
    id: str
    """The unique identifier of the collection in which to create the index."""

    index_name: str = Field(alias="indexName")
    """The name of the index to create. Index names must be lowercase and can't begin with underscores (_) or hyphens
    (-)."""

    index_schema: Optional[dict[str, Any]] = Field(default=UNSET, alias="indexSchema")
    """The JSON schema definition for the index, including field mappings and settings."""


class CreateIndexRequestDict(TypedDict):
    id: str
    index_name: str
    index_schema: NotRequired[dict[str, Any]]
