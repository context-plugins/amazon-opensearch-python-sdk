from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capability_base_response_config import CapabilityBaseResponseConfig, CapabilityBaseResponseConfigDict
from .enums.status_variant_tdukch import StatusVariantTdukchOrStr


class RegisterCapabilityResponse(SdkBaseModel):
    capability_name: Optional[str] = Field(default=UNSET, alias="capabilityName")
    """The name of the registered capability."""

    application_id: Optional[str] = Field(default=UNSET, alias="applicationId")
    """The unique identifier of the OpenSearch UI application."""

    status: Optional[StatusVariantTdukchOrStr] = UNSET
    """The current status of the capability. Possible values: creating, create_failed, active, updating, update_failed,
    deleting, delete_failed."""

    capability_config: Optional[CapabilityBaseResponseConfig] = Field(default=UNSET, alias="capabilityConfig")
    """Exactly one member is set."""


class RegisterCapabilityResponseDict(TypedDict):
    capability_name: NotRequired[str]
    application_id: NotRequired[str]
    status: NotRequired[StatusVariantTdukchOrStr]
    capability_config: NotRequired[CapabilityBaseResponseConfigDict]
