from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_strategy_override_options import (
    DeploymentStrategyOverrideOptions,
    DeploymentStrategyOverrideOptionsDict,
)


class EsUpgradeDomain201511Request(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    target_version: str = Field(alias="TargetVersion")
    """The version of Elasticsearch that you intend to upgrade the domain to."""

    perform_check_only: Optional[bool] = Field(default=UNSET, alias="PerformCheckOnly")
    """This flag, when set to True, indicates that an Upgrade Eligibility Check needs to be performed. This will not
    actually perform the Upgrade."""

    deployment_strategy_options: Optional[DeploymentStrategyOverrideOptions] = Field(
        default=UNSET, alias="DeploymentStrategyOptions"
    )


class EsUpgradeDomain201511RequestDict(TypedDict):
    domain_name: str
    target_version: str
    perform_check_only: NotRequired[bool]
    deployment_strategy_options: NotRequired[DeploymentStrategyOverrideOptionsDict]
