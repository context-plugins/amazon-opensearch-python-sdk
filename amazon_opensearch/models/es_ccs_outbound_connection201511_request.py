from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_information import DomainInformation, DomainInformationDict


class EsCcsOutboundConnection201511Request(SdkBaseModel):
    source_domain_info: DomainInformation = Field(alias="SourceDomainInfo")
    destination_domain_info: DomainInformation = Field(alias="DestinationDomainInfo")
    connection_alias: str = Field(alias="ConnectionAlias")
    """Specifies the connection alias that will be used by the customer for this connection."""


class EsCcsOutboundConnection201511RequestDict(TypedDict):
    source_domain_info: DomainInformationDict
    destination_domain_info: DomainInformationDict
    connection_alias: str
