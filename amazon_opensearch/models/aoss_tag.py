from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AossTag(SdkBaseModel):
    key: str
    """The key to use in the tag."""

    value: str
    """The value of the tag."""


class AossTagDict(TypedDict):
    key: str
    value: str
