from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipelineDestination(SdkBaseModel):
    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """The name of the service receiving data from the pipeline."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """The endpoint receiving data from the pipeline."""


class PipelineDestinationDict(TypedDict):
    service_name: NotRequired[str]
    endpoint: NotRequired[str]
