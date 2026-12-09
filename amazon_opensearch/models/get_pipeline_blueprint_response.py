from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_blueprint import PipelineBlueprint, PipelineBlueprintDict


class GetPipelineBlueprintResponse(SdkBaseModel):
    blueprint: Optional[PipelineBlueprint] = Field(default=UNSET, alias="Blueprint")
    format: Optional[str] = Field(default=UNSET, alias="Format")
    """The format of the blueprint."""


class GetPipelineBlueprintResponseDict(TypedDict):
    blueprint: NotRequired[PipelineBlueprintDict]
    format: NotRequired[str]
