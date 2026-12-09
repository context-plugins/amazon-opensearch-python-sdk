from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SoftwareUpdateOptions(SdkBaseModel):
    auto_software_update_enabled: Optional[bool] = Field(default=UNSET, alias="AutoSoftwareUpdateEnabled")
    """Whether automatic service software updates are enabled for the domain."""

    use_latest_service_software_for_blue_green: Optional[bool] = Field(
        default=UNSET, alias="UseLatestServiceSoftwareForBlueGreen"
    )
    """Whether the domain should use the latest service software version during a blue/green deployment. If enabled, the
    domain will automatically use the latest available service software when a blue/green deployment is triggered."""


class SoftwareUpdateOptionsDict(TypedDict):
    auto_software_update_enabled: NotRequired[bool]
    use_latest_service_software_for_blue_green: NotRequired[bool]
