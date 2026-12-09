from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AossGetIndexResponse(SdkBaseModel):
    index_schema: Optional[dict[str, Any]] = Field(default=UNSET, alias="indexSchema")
    """The JSON schema definition for the index, including field mappings and settings."""


class AossGetIndexResponseDict(TypedDict):
    index_schema: NotRequired[dict[str, Any]]
