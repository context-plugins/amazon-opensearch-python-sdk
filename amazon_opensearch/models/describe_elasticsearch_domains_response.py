from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .elasticsearch_domain_status import ElasticsearchDomainStatus, ElasticsearchDomainStatusDict


class DescribeElasticsearchDomainsResponse(SdkBaseModel):
    domain_status_list: list[ElasticsearchDomainStatus] = Field(alias="DomainStatusList")
    """The status of the domains requested in the DescribeElasticsearchDomains request."""


class DescribeElasticsearchDomainsResponseDict(TypedDict):
    domain_status_list: list[ElasticsearchDomainStatusDict]
