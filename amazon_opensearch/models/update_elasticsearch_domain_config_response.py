from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .elasticsearch_domain_config import ElasticsearchDomainConfig, ElasticsearchDomainConfigDict
from .es_dry_run_results import EsDryRunResults, EsDryRunResultsDict


class UpdateElasticsearchDomainConfigResponse(SdkBaseModel):
    domain_config: ElasticsearchDomainConfig = Field(alias="DomainConfig")
    dry_run_results: Optional[EsDryRunResults] = Field(default=UNSET, alias="DryRunResults")


class UpdateElasticsearchDomainConfigResponseDict(TypedDict):
    domain_config: ElasticsearchDomainConfigDict
    dry_run_results: NotRequired[EsDryRunResultsDict]
