from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BufferOptions(SdkBaseModel):
    persistent_buffer_enabled: bool = Field(alias="PersistentBufferEnabled")
    """Whether persistent buffering should be enabled."""


class BufferOptionsDict(TypedDict):
    persistent_buffer_enabled: bool
