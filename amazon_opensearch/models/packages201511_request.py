from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_package_source import EsPackageSource, EsPackageSourceDict


class Packages201511Request(SdkBaseModel):
    package_name: str = Field(alias="PackageName")
    """Unique identifier for the package."""

    package_type: Literal["TXT-DICTIONARY"] = Field(default="TXT-DICTIONARY", alias="PackageType")
    """Type of package. Currently supports only TXT-DICTIONARY."""

    package_description: Optional[str] = Field(default=UNSET, alias="PackageDescription")
    """Description of the package."""

    package_source: EsPackageSource = Field(alias="PackageSource")


class Packages201511RequestDict(TypedDict):
    package_name: str
    package_type: Literal["TXT-DICTIONARY"]
    package_description: NotRequired[str]
    package_source: EsPackageSourceDict
