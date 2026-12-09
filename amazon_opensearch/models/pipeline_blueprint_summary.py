from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipelineBlueprintSummary(SdkBaseModel):
    blueprint_name: Optional[str] = Field(default=UNSET, alias="BlueprintName")
    """The name of the blueprint."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the blueprint."""

    display_description: Optional[str] = Field(default=UNSET, alias="DisplayDescription")
    """A description of the blueprint."""

    service: Optional[str] = Field(default=UNSET, alias="Service")
    """The name of the service that the blueprint is associated with."""

    use_case: Optional[str] = Field(default=UNSET, alias="UseCase")
    """The use case that the blueprint relates to."""


class PipelineBlueprintSummaryDict(TypedDict):
    blueprint_name: NotRequired[str]
    display_name: NotRequired[str]
    display_description: NotRequired[str]
    service: NotRequired[str]
    use_case: NotRequired[str]
