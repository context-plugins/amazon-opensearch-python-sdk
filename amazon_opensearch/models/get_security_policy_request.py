from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSecurityPolicyRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of security policy."""

    name: str
    """The name of the security policy."""


class GetSecurityPolicyRequestDict(TypedDict):
    type_: str
    name: str
