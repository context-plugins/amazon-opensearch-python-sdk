from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EsDomainInfo201511Request(SdkBaseModel):
    domain_names: list[str] = Field(alias="DomainNames")
    """The Elasticsearch domains for which you want information."""


class EsDomainInfo201511RequestDict(TypedDict):
    domain_names: list[str]
