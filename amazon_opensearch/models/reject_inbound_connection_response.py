from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .inbound_connection import InboundConnection, InboundConnectionDict


class RejectInboundConnectionResponse(SdkBaseModel):
    connection: Optional[InboundConnection] = Field(default=UNSET, alias="Connection")


class RejectInboundConnectionResponseDict(TypedDict):
    connection: NotRequired[InboundConnectionDict]
