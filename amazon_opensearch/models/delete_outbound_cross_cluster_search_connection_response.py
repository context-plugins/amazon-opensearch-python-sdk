from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .outbound_cross_cluster_search_connection import (
    OutboundCrossClusterSearchConnection,
    OutboundCrossClusterSearchConnectionDict,
)


class DeleteOutboundCrossClusterSearchConnectionResponse(SdkBaseModel):
    cross_cluster_search_connection: Optional[OutboundCrossClusterSearchConnection] = Field(
        default=UNSET, alias="CrossClusterSearchConnection"
    )


class DeleteOutboundCrossClusterSearchConnectionResponseDict(TypedDict):
    cross_cluster_search_connection: NotRequired[OutboundCrossClusterSearchConnectionDict]
