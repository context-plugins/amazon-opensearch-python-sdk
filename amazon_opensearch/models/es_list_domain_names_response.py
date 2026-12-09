from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_domain_info import EsDomainInfo, EsDomainInfoDict


class EsListDomainNamesResponse(SdkBaseModel):
    domain_names: Optional[list[EsDomainInfo]] = Field(default=UNSET, alias="DomainNames")
    """List of domain names and respective engine types."""


class EsListDomainNamesResponseDict(TypedDict):
    domain_names: NotRequired[list[EsDomainInfoDict]]
