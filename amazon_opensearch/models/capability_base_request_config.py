from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapabilityBaseRequestConfig(SdkBaseModel):
    """Exactly one member is set."""

    ai_config: Optional[dict[str, Any]] = Field(default=UNSET, alias="aiConfig")


class CapabilityBaseRequestConfigDict(TypedDict):
    ai_config: NotRequired[dict[str, Any]]
