from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchVpcEndpointsDescribe202111Request(SdkBaseModel):
    vpc_endpoint_ids: list[str] = Field(alias="VpcEndpointIds")
    """The unique identifiers of the endpoints to get information about."""


class OpensearchVpcEndpointsDescribe202111RequestDict(TypedDict):
    vpc_endpoint_ids: list[str]
