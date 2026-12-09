from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .node_to_node_encryption_options import NodeToNodeEncryptionOptions, NodeToNodeEncryptionOptionsDict
from .option_status import OptionStatus, OptionStatusDict


class NodeToNodeEncryptionOptionsStatus(SdkBaseModel):
    options: NodeToNodeEncryptionOptions = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class NodeToNodeEncryptionOptionsStatusDict(TypedDict):
    options: NodeToNodeEncryptionOptionsDict
    status: OptionStatusDict
