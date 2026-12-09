from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RollbackServiceSoftwareOptions(SdkBaseModel):
    current_version: Optional[str] = Field(default=UNSET, alias="CurrentVersion")
    """The current service software version on the domain."""

    new_version: Optional[str] = Field(default=UNSET, alias="NewVersion")
    """The service software version that the domain will roll back to."""

    rollback_available: Optional[bool] = Field(default=UNSET, alias="RollbackAvailable")
    """Whether a service software rollback is available for the domain."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the rollback status."""


class RollbackServiceSoftwareOptionsDict(TypedDict):
    current_version: NotRequired[str]
    new_version: NotRequired[str]
    rollback_available: NotRequired[bool]
    description: NotRequired[str]
