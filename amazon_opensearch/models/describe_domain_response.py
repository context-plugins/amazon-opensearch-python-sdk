from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_status import DomainStatus, DomainStatusDict


class DescribeDomainResponse(SdkBaseModel):
    domain_status: DomainStatus = Field(alias="DomainStatus")


class DescribeDomainResponseDict(TypedDict):
    domain_status: DomainStatusDict
