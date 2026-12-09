from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .change_progress_details import ChangeProgressDetails, ChangeProgressDetailsDict
from .deployment_strategy_override_options import (
    DeploymentStrategyOverrideOptions,
    DeploymentStrategyOverrideOptionsDict,
)


class UpgradeDomainResponse(SdkBaseModel):
    upgrade_id: Optional[str] = Field(default=UNSET, alias="UpgradeId")
    """The unique identifier of the domain upgrade."""

    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The name of the domain that was upgraded."""

    target_version: Optional[str] = Field(default=UNSET, alias="TargetVersion")
    """OpenSearch or Elasticsearch version that the domain was upgraded to."""

    perform_check_only: Optional[bool] = Field(default=UNSET, alias="PerformCheckOnly")
    """When true, indicates that an upgrade eligibility check was performed."""

    advanced_options: Optional[dict[str, str]] = Field(default=UNSET, alias="AdvancedOptions")
    """The advanced options configuration for the domain."""

    deployment_strategy_options: Optional[DeploymentStrategyOverrideOptions] = Field(
        default=UNSET, alias="DeploymentStrategyOptions"
    )
    change_progress_details: Optional[ChangeProgressDetails] = Field(default=UNSET, alias="ChangeProgressDetails")


class UpgradeDomainResponseDict(TypedDict):
    upgrade_id: NotRequired[str]
    domain_name: NotRequired[str]
    target_version: NotRequired[str]
    perform_check_only: NotRequired[bool]
    advanced_options: NotRequired[dict[str, str]]
    deployment_strategy_options: NotRequired[DeploymentStrategyOverrideOptionsDict]
    change_progress_details: NotRequired[ChangeProgressDetailsDict]
