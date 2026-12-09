from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAccessPolicyRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """Tye type of policy. Currently, the only supported value is data."""

    name: str
    """The name of the access policy."""


class GetAccessPolicyRequestDict(TypedDict):
    type_: str
    name: str
