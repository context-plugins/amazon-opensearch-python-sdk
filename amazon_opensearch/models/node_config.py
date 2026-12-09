from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class NodeConfig(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """A boolean value indicating whether a specific node type is active or inactive."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The instance type of a particular node within the cluster."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of nodes of a specific type within the cluster."""


class NodeConfigDict(TypedDict):
    enabled: NotRequired[bool]
    type_: NotRequired[TypeOrStr]
    count: NotRequired[int]
