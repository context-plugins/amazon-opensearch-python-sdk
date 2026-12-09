from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LifecyclePolicyIdentifier(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of lifecycle policy."""

    name: str
    """The name of the lifecycle policy."""


class LifecyclePolicyIdentifierDict(TypedDict):
    type_: str
    name: str
