from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .es_option_status import EsOptionStatus, EsOptionStatusDict


class ElasticsearchVersionStatus(SdkBaseModel):
    options: str = Field(alias="Options")
    """Specifies the Elasticsearch version for the specified Elasticsearch domain."""

    status: EsOptionStatus = Field(alias="Status")


class ElasticsearchVersionStatusDict(TypedDict):
    options: str
    status: EsOptionStatusDict
