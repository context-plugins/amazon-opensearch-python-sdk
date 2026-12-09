from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_blueprint_summary import PipelineBlueprintSummary, PipelineBlueprintSummaryDict


class ListPipelineBlueprintsResponse(SdkBaseModel):
    blueprints: Optional[list[PipelineBlueprintSummary]] = Field(default=UNSET, alias="Blueprints")
    """A list of available blueprints for Data Prepper."""


class ListPipelineBlueprintsResponseDict(TypedDict):
    blueprints: NotRequired[list[PipelineBlueprintSummaryDict]]
