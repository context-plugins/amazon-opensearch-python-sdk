from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retention_options import RetentionOptions, RetentionOptionsDict


class ClonedBlueGreenOptions(SdkBaseModel):
    retention_options: Optional[RetentionOptions] = Field(default=UNSET, alias="RetentionOptions")
    """Exactly one member is set."""


class ClonedBlueGreenOptionsDict(TypedDict):
    retention_options: NotRequired[RetentionOptionsDict]
