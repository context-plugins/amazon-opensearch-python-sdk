from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NodeToNodeEncryptionOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """True to enable node-to-node encryption."""


class NodeToNodeEncryptionOptionsDict(TypedDict):
    enabled: NotRequired[bool]
