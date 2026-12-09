from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetVpcEndpointRequest(SdkBaseModel):
    ids: list[str]
    """A list of VPC endpoint identifiers."""


class BatchGetVpcEndpointRequestDict(TypedDict):
    ids: list[str]
