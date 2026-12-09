from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_strategy_override_options import (
    DeploymentStrategyOverrideOptions,
    DeploymentStrategyOverrideOptionsDict,
)
from .es_change_progress_details import EsChangeProgressDetails, EsChangeProgressDetailsDict


class UpgradeElasticsearchDomainResponse(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    target_version: Optional[str] = Field(default=UNSET, alias="TargetVersion")
    """The version of Elasticsearch that you intend to upgrade the domain to."""

    perform_check_only: Optional[bool] = Field(default=UNSET, alias="PerformCheckOnly")
    """This flag, when set to True, indicates that an Upgrade Eligibility Check needs to be performed. This will not
    actually perform the Upgrade."""

    deployment_strategy_options: Optional[DeploymentStrategyOverrideOptions] = Field(
        default=UNSET, alias="DeploymentStrategyOptions"
    )
    change_progress_details: Optional[EsChangeProgressDetails] = Field(default=UNSET, alias="ChangeProgressDetails")


class UpgradeElasticsearchDomainResponseDict(TypedDict):
    domain_name: NotRequired[str]
    target_version: NotRequired[str]
    perform_check_only: NotRequired[bool]
    deployment_strategy_options: NotRequired[DeploymentStrategyOverrideOptionsDict]
    change_progress_details: NotRequired[EsChangeProgressDetailsDict]
