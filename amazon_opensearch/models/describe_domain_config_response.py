from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_config import DomainConfig, DomainConfigDict


class DescribeDomainConfigResponse(SdkBaseModel):
    domain_config: DomainConfig = Field(alias="DomainConfig")


class DescribeDomainConfigResponseDict(TypedDict):
    domain_config: DomainConfigDict
