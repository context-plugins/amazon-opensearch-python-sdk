from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OsisResourcePolicy202211Request(SdkBaseModel):
    policy: str = Field(alias="Policy")
    """The resource-based policy document in JSON format."""


class OsisResourcePolicy202211RequestDict(TypedDict):
    policy: str
