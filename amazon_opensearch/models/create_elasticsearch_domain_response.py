from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .elasticsearch_domain_status import ElasticsearchDomainStatus, ElasticsearchDomainStatusDict


class CreateElasticsearchDomainResponse(SdkBaseModel):
    domain_status: Optional[ElasticsearchDomainStatus] = Field(default=UNSET, alias="DomainStatus")


class CreateElasticsearchDomainResponseDict(TypedDict):
    domain_status: NotRequired[ElasticsearchDomainStatusDict]
