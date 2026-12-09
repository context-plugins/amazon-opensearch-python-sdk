from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchDomainIndex202111Request(SdkBaseModel):
    index_name: str = Field(alias="IndexName")
    """The name of the index to create. Must be between 1 and 255 characters and follow OpenSearch naming
    conventions."""

    index_schema: dict[str, Any] = Field(alias="IndexSchema")
    """The JSON schema defining index mappings, settings, and semantic enrichment configuration. The schema specifies
    which text fields should be automatically enriched for semantic search capabilities and includes OpenSearch index
    configuration parameters."""


class OpensearchDomainIndex202111RequestDict(TypedDict):
    index_name: str
    index_schema: dict[str, Any]
