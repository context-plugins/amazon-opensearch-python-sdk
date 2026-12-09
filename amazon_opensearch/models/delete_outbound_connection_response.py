from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .outbound_connection import OutboundConnection, OutboundConnectionDict


class DeleteOutboundConnectionResponse(SdkBaseModel):
    connection: Optional[OutboundConnection] = Field(default=UNSET, alias="Connection")


class DeleteOutboundConnectionResponseDict(TypedDict):
    connection: NotRequired[OutboundConnectionDict]
