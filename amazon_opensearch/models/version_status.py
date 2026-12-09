from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .option_status import OptionStatus, OptionStatusDict


class VersionStatus(SdkBaseModel):
    options: str = Field(alias="Options")
    """The OpenSearch or Elasticsearch version for the specified domain."""

    status: OptionStatus = Field(alias="Status")


class VersionStatusDict(TypedDict):
    options: str
    status: OptionStatusDict
