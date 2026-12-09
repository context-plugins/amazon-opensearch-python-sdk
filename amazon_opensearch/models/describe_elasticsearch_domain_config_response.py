from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .elasticsearch_domain_config import ElasticsearchDomainConfig, ElasticsearchDomainConfigDict


class DescribeElasticsearchDomainConfigResponse(SdkBaseModel):
    domain_config: ElasticsearchDomainConfig = Field(alias="DomainConfig")


class DescribeElasticsearchDomainConfigResponseDict(TypedDict):
    domain_config: ElasticsearchDomainConfigDict
