from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline import Pipeline, PipelineDict


class UpdatePipelineResponse(SdkBaseModel):
    pipeline: Optional[Pipeline] = Field(default=UNSET, alias="Pipeline")


class UpdatePipelineResponseDict(TypedDict):
    pipeline: NotRequired[PipelineDict]
