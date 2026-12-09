from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EsServiceSoftwareUpdateCancel201511Request(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the domain that you want to stop the latest service software update on."""


class EsServiceSoftwareUpdateCancel201511RequestDict(TypedDict):
    domain_name: str
