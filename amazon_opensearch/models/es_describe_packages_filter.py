from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_es_describe_packages_filter import NameEsDescribePackagesFilterOrStr


class EsDescribePackagesFilter(SdkBaseModel):
    name: Optional[NameEsDescribePackagesFilterOrStr] = Field(default=UNSET, alias="Name")
    """Any field from PackageDetails."""

    value: Optional[list[str]] = Field(default=UNSET, alias="Value")
    """A non-empty list of values for the specified field."""


class EsDescribePackagesFilterDict(TypedDict):
    name: NotRequired[NameEsDescribePackagesFilterOrStr]
    value: NotRequired[list[str]]
