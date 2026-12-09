from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchServiceSoftwareUpdateCancel202111Request(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """Name of the OpenSearch Service domain that you want to cancel the service software update on."""


class OpensearchServiceSoftwareUpdateCancel202111RequestDict(TypedDict):
    domain_name: str
