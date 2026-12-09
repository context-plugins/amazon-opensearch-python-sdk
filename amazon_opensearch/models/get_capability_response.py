from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capability_extended_response_config import CapabilityExtendedResponseConfig, CapabilityExtendedResponseConfigDict
from .capability_failure import CapabilityFailure, CapabilityFailureDict
from .enums.status_variant_tdukch import StatusVariantTdukchOrStr


class GetCapabilityResponse(SdkBaseModel):
    capability_name: Optional[str] = Field(default=UNSET, alias="capabilityName")
    """The name of the capability."""

    application_id: Optional[str] = Field(default=UNSET, alias="applicationId")
    """The unique identifier of the OpenSearch UI application."""

    status: Optional[StatusVariantTdukchOrStr] = UNSET
    """The current status of the capability. Possible values: creating, create_failed, active, updating, update_failed,
    deleting, delete_failed."""

    capability_config: Optional[CapabilityExtendedResponseConfig] = Field(default=UNSET, alias="capabilityConfig")
    """Exactly one member is set."""

    failures: Optional[list[CapabilityFailure]] = UNSET
    """A list of failures associated with the capability, if any. Each failure includes a reason and details about what
    went wrong."""


class GetCapabilityResponseDict(TypedDict):
    capability_name: NotRequired[str]
    application_id: NotRequired[str]
    status: NotRequired[StatusVariantTdukchOrStr]
    capability_config: NotRequired[CapabilityExtendedResponseConfigDict]
    failures: NotRequired[list[CapabilityFailureDict]]
