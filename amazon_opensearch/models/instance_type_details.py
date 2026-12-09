from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_type_instance_type_details import InstanceTypeInstanceTypeDetailsOrStr


class InstanceTypeDetails(SdkBaseModel):
    instance_type: Optional[InstanceTypeInstanceTypeDetailsOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    encryption_enabled: Optional[bool] = Field(default=UNSET, alias="EncryptionEnabled")
    """Whether encryption at rest and node-to-node encryption are supported for the instance type."""

    cognito_enabled: Optional[bool] = Field(default=UNSET, alias="CognitoEnabled")
    """Whether Amazon Cognito access is supported for the instance type."""

    app_logs_enabled: Optional[bool] = Field(default=UNSET, alias="AppLogsEnabled")
    """Whether logging is supported for the instance type."""

    advanced_security_enabled: Optional[bool] = Field(default=UNSET, alias="AdvancedSecurityEnabled")
    """Whether fine-grained access control is supported for the instance type."""

    warm_enabled: Optional[bool] = Field(default=UNSET, alias="WarmEnabled")
    """Whether UltraWarm is supported for the instance type."""

    instance_role: Optional[list[str]] = Field(default=UNSET, alias="InstanceRole")
    """Whether the instance acts as a data node, a dedicated master node, or an UltraWarm node."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The supported Availability Zones for the instance type."""


class InstanceTypeDetailsDict(TypedDict):
    instance_type: NotRequired[InstanceTypeInstanceTypeDetailsOrStr]
    encryption_enabled: NotRequired[bool]
    cognito_enabled: NotRequired[bool]
    app_logs_enabled: NotRequired[bool]
    advanced_security_enabled: NotRequired[bool]
    warm_enabled: NotRequired[bool]
    instance_role: NotRequired[list[str]]
    availability_zones: NotRequired[list[str]]
