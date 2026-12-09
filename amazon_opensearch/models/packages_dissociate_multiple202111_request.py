from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PackagesDissociateMultiple202111Request(SdkBaseModel):
    package_list: list[str] = Field(alias="PackageList")
    """A list of package IDs to be dissociated from a domain."""

    domain_name: str = Field(alias="DomainName")


class PackagesDissociateMultiple202111RequestDict(TypedDict):
    package_list: list[str]
    domain_name: str
