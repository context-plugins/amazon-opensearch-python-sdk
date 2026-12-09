from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_strategy_override_options import (
    DeploymentStrategyOverrideOptions,
    DeploymentStrategyOverrideOptionsDict,
)


class OpensearchUpgradeDomain202111Request(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """Name of the OpenSearch Service domain that you want to upgrade."""

    target_version: str = Field(alias="TargetVersion")
    """OpenSearch or Elasticsearch version to which you want to upgrade, in the format Opensearch_X.Y or
    Elasticsearch_X.Y."""

    perform_check_only: Optional[bool] = Field(default=UNSET, alias="PerformCheckOnly")
    """When true, indicates that an upgrade eligibility check needs to be performed. Does not actually perform the
    upgrade."""

    advanced_options: Optional[dict[str, str]] = Field(default=UNSET, alias="AdvancedOptions")
    """Only supports the override_main_response_version parameter and not other advanced options. You can only include
    this option when upgrading to an OpenSearch version. Specifies whether the domain reports its version as 7.10 so
    that it continues to work with Elasticsearch OSS clients and plugins."""

    deployment_strategy_options: Optional[DeploymentStrategyOverrideOptions] = Field(
        default=UNSET, alias="DeploymentStrategyOptions"
    )


class OpensearchUpgradeDomain202111RequestDict(TypedDict):
    domain_name: str
    target_version: str
    perform_check_only: NotRequired[bool]
    advanced_options: NotRequired[dict[str, str]]
    deployment_strategy_options: NotRequired[DeploymentStrategyOverrideOptionsDict]
