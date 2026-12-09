from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_nodes_status import DomainNodesStatus, DomainNodesStatusDict


class DescribeDomainNodesResponse(SdkBaseModel):
    domain_nodes_status_list: Optional[list[DomainNodesStatus]] = Field(default=UNSET, alias="DomainNodesStatusList")
    """Contains nodes information list DomainNodesStatusList with details about the all nodes on the requested
    domain."""


class DescribeDomainNodesResponseDict(TypedDict):
    domain_nodes_status_list: NotRequired[list[DomainNodesStatusDict]]
