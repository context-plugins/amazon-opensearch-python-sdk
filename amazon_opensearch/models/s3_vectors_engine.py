from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3VectorsEngine(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Enables S3 vectors engine features."""


class S3VectorsEngineDict(TypedDict):
    enabled: NotRequired[bool]
