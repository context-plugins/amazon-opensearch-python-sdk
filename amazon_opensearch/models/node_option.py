from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.node_type import NodeTypeOrStr
from .node_config import NodeConfig, NodeConfigDict


class NodeOption(SdkBaseModel):
    node_type: Optional[NodeTypeOrStr] = Field(default=UNSET, alias="NodeType")
    """Defines the type of node, such as coordinating nodes."""

    node_config: Optional[NodeConfig] = Field(default=UNSET, alias="NodeConfig")


class NodeOptionDict(TypedDict):
    node_type: NotRequired[NodeTypeOrStr]
    node_config: NotRequired[NodeConfigDict]
