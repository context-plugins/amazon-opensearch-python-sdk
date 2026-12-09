from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateIndexRequest(SdkBaseModel):
    id: str
    """The unique identifier of the collection containing the index to update."""

    index_name: str = Field(alias="indexName")
    """The name of the index to update."""

    index_schema: Optional[dict[str, Any]] = Field(default=UNSET, alias="indexSchema")
    """The updated JSON schema definition for the index, including field mappings and settings."""


class UpdateIndexRequestDict(TypedDict):
    id: str
    index_name: str
    index_schema: NotRequired[dict[str, Any]]
