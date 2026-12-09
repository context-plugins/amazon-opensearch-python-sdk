from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.current_state import CurrentStateOrStr
from .enums.desired_state import DesiredStateOrStr


class NaturalLanguageQueryGenerationOptionsOutput(SdkBaseModel):
    desired_state: Optional[DesiredStateOrStr] = Field(default=UNSET, alias="DesiredState")
    """The desired state of the natural language query generation feature. Valid values are ENABLED and DISABLED."""

    current_state: Optional[CurrentStateOrStr] = Field(default=UNSET, alias="CurrentState")
    """The current state of the natural language query generation feature, indicating completion, in progress, or
    failure."""


class NaturalLanguageQueryGenerationOptionsOutputDict(TypedDict):
    desired_state: NotRequired[DesiredStateOrStr]
    current_state: NotRequired[CurrentStateOrStr]
