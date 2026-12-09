from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline import Pipeline, PipelineDict


class StopPipelineResponse(SdkBaseModel):
    pipeline: Optional[Pipeline] = Field(default=UNSET, alias="Pipeline")


class StopPipelineResponseDict(TypedDict):
    pipeline: NotRequired[PipelineDict]
