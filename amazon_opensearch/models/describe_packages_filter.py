from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name import NameOrStr


class DescribePackagesFilter(SdkBaseModel):
    name: Optional[NameOrStr] = Field(default=UNSET, alias="Name")
    """Any field from PackageDetails."""

    value: Optional[list[str]] = Field(default=UNSET, alias="Value")
    """A non-empty list of values for the specified filter field."""


class DescribePackagesFilterDict(TypedDict):
    name: NotRequired[NameOrStr]
    value: NotRequired[list[str]]
