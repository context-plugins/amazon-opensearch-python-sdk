from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The tag key. Tag keys must be unique for the domain to which they are attached."""

    value: str = Field(alias="Value")
    """The value assigned to the corresponding tag key. Tag values can be null and don't have to be unique in a tag set.
    For example, you can have a key value pair in a tag set of project : Trinity and cost-center : Trinity"""


class TagModelDict(TypedDict):
    key: str
    value: str
