from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_status import DomainStatus, DomainStatusDict


class DescribeDomainsResponse(SdkBaseModel):
    domain_status_list: list[DomainStatus] = Field(alias="DomainStatusList")
    """The status of the requested domains."""


class DescribeDomainsResponseDict(TypedDict):
    domain_status_list: list[DomainStatusDict]
