from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inbound_cross_cluster_search_connection import (
    InboundCrossClusterSearchConnection,
    InboundCrossClusterSearchConnectionDict,
)


class DeleteInboundCrossClusterSearchConnectionResponse(SdkBaseModel):
    cross_cluster_search_connection: Optional[InboundCrossClusterSearchConnection] = Field(
        default=UNSET, alias="CrossClusterSearchConnection"
    )


class DeleteInboundCrossClusterSearchConnectionResponseDict(TypedDict):
    cross_cluster_search_connection: NotRequired[InboundCrossClusterSearchConnectionDict]
