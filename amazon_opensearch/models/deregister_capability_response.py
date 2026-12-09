from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class DeregisterCapabilityResponse(SdkBaseModel):
    status: Optional[StatusOrStr] = UNSET
    """The status of the deregistration operation. Returns deleting when the capability is being removed."""


class DeregisterCapabilityResponseDict(TypedDict):
    status: NotRequired[StatusOrStr]
