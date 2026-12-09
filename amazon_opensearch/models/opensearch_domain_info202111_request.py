from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchDomainInfo202111Request(SdkBaseModel):
    domain_names: list[str] = Field(alias="DomainNames")
    """Array of OpenSearch Service domain names that you want information about. You must specify at least one domain
    name."""


class OpensearchDomainInfo202111RequestDict(TypedDict):
    domain_names: list[str]
