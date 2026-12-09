from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .elasticsearch_domain_status import ElasticsearchDomainStatus, ElasticsearchDomainStatusDict


class DescribeElasticsearchDomainResponse(SdkBaseModel):
    domain_status: ElasticsearchDomainStatus = Field(alias="DomainStatus")


class DescribeElasticsearchDomainResponseDict(TypedDict):
    domain_status: ElasticsearchDomainStatusDict
