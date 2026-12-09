from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipelineStatusReason(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of why a pipeline has a certain status."""


class PipelineStatusReasonDict(TypedDict):
    description: NotRequired[str]
