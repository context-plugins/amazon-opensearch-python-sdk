from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetIndexResponse(SdkBaseModel):
    index_schema: dict[str, Any] = Field(alias="IndexSchema")
    """The JSON schema of the index including mappings, settings, and semantic enrichment configuration."""


class GetIndexResponseDict(TypedDict):
    index_schema: dict[str, Any]
