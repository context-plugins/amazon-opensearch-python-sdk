from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchServiceSoftwareUpdateRollback202111Request(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the domain to roll back the service software update on."""


class OpensearchServiceSoftwareUpdateRollback202111RequestDict(TypedDict):
    domain_name: str
