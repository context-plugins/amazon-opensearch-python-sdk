from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_info import DomainInfo, DomainInfoDict


class ListDomainNamesResponse(SdkBaseModel):
    domain_names: Optional[list[DomainInfo]] = Field(default=UNSET, alias="DomainNames")
    """The names of all OpenSearch Service domains owned by the current user and their respective engine types."""


class ListDomainNamesResponseDict(TypedDict):
    domain_names: NotRequired[list[DomainInfoDict]]
