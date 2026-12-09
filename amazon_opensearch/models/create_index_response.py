from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_open_search_service_index_api import StatusAmazonOpenSearchServiceIndexApiOrStr


class CreateIndexResponse(SdkBaseModel):
    status: StatusAmazonOpenSearchServiceIndexApiOrStr = Field(alias="Status")
    """The status of the index creation operation."""


class CreateIndexResponseDict(TypedDict):
    status: StatusAmazonOpenSearchServiceIndexApiOrStr
