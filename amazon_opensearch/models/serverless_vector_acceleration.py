from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerlessVectorAcceleration(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies whether serverless vector acceleration is enabled for the domain."""


class ServerlessVectorAccelerationDict(TypedDict):
    enabled: NotRequired[bool]
