from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class CapabilityFailure(SdkBaseModel):
    reason: Optional[ReasonOrStr] = UNSET
    """The reason for the capability failure. Possible values: KMS_KEY_INSUFFICIENT_PERMISSION."""

    details: Optional[str] = UNSET
    """Additional details about the capability failure."""


class CapabilityFailureDict(TypedDict):
    reason: NotRequired[ReasonOrStr]
    details: NotRequired[str]
