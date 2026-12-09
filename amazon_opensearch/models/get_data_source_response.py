from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_type import DataSourceType, DataSourceTypeDict
from .enums.status_amazon_open_search_service_data_source_api import StatusAmazonOpenSearchServiceDataSourceApiOrStr


class GetDataSourceResponse(SdkBaseModel):
    data_source_type: Optional[DataSourceType] = Field(default=UNSET, alias="DataSourceType")
    """Exactly one member is set."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the data source."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the data source."""

    status: Optional[StatusAmazonOpenSearchServiceDataSourceApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the data source."""


class GetDataSourceResponseDict(TypedDict):
    data_source_type: NotRequired[DataSourceTypeDict]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusAmazonOpenSearchServiceDataSourceApiOrStr]
