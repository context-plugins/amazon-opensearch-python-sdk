from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapabilityExtendedResponseConfig(SdkBaseModel):
    """Exactly one member is set."""

    ai_config: Optional[dict[str, Any]] = Field(default=UNSET, alias="aiConfig")


class CapabilityExtendedResponseConfigDict(TypedDict):
    ai_config: NotRequired[dict[str, Any]]
