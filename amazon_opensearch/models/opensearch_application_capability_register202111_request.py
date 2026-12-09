from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .capability_base_request_config import CapabilityBaseRequestConfig, CapabilityBaseRequestConfigDict


class OpensearchApplicationCapabilityRegister202111Request(SdkBaseModel):
    capability_name: str = Field(alias="capabilityName")
    """The name of the capability to register. Must be between 3 and 30 characters and contain only alphanumeric
    characters and hyphens. This identifies the type of capability being enabled for the application. For registering AI
    Assistant capability, use ai-capability"""

    capability_config: CapabilityBaseRequestConfig = Field(alias="capabilityConfig")
    """Exactly one member is set."""


class OpensearchApplicationCapabilityRegister202111RequestDict(TypedDict):
    capability_name: str
    capability_config: CapabilityBaseRequestConfigDict
