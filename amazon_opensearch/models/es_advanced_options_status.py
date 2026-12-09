from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .es_option_status import EsOptionStatus, EsOptionStatusDict


class EsAdvancedOptionsStatus(SdkBaseModel):
    options: dict[str, str] = Field(alias="Options")
    """Specifies the status of advanced options for the specified Elasticsearch domain."""

    status: EsOptionStatus = Field(alias="Status")


class EsAdvancedOptionsStatusDict(TypedDict):
    options: dict[str, str]
    status: EsOptionStatusDict
