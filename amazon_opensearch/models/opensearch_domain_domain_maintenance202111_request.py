from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_amazon_open_search_service_operations_api import ActionAmazonOpenSearchServiceOperationsApiOrStr


class OpensearchDomainDomainMaintenance202111Request(SdkBaseModel):
    action: ActionAmazonOpenSearchServiceOperationsApiOrStr = Field(alias="Action")
    """The name of the action."""

    node_id: Optional[str] = Field(default=UNSET, alias="NodeId")
    """The ID of the data node."""


class OpensearchDomainDomainMaintenance202111RequestDict(TypedDict):
    action: ActionAmazonOpenSearchServiceOperationsApiOrStr
    node_id: NotRequired[str]
