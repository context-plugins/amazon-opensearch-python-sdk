from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsNodeToNodeEncryptionOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specify true to enable node-to-node encryption."""


class EsNodeToNodeEncryptionOptionsDict(TypedDict):
    enabled: NotRequired[bool]
