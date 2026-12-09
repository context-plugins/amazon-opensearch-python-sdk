from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.desired_state import DesiredStateOrStr


class NaturalLanguageQueryGenerationOptionsInput(SdkBaseModel):
    desired_state: Optional[DesiredStateOrStr] = Field(default=UNSET, alias="DesiredState")
    """The desired state of the natural language query generation feature. Valid values are ENABLED and DISABLED."""


class NaturalLanguageQueryGenerationOptionsInputDict(TypedDict):
    desired_state: NotRequired[DesiredStateOrStr]
