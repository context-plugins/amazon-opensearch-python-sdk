from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.policy import PolicyOrStr


class DivergentField(SdkBaseModel):
    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The location of the field within the item."""

    source_value: Optional[str] = Field(default=UNSET, alias="SourceValue")
    """The field's value on the source domain."""

    target_value: Optional[str] = Field(default=UNSET, alias="TargetValue")
    """The field's value on the target domain."""

    policy: Optional[PolicyOrStr] = Field(default=UNSET, alias="Policy")
    """How the comparison treats this field."""


class DivergentFieldDict(TypedDict):
    path: NotRequired[str]
    source_value: NotRequired[str]
    target_value: NotRequired[str]
    policy: NotRequired[PolicyOrStr]
