from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_details import DataSourceDetails, DataSourceDetailsDict


class ListDataSourcesResponse(SdkBaseModel):
    data_sources: Optional[list[DataSourceDetails]] = Field(default=UNSET, alias="DataSources")
    """A list of data sources associated with specified domain."""


class ListDataSourcesResponseDict(TypedDict):
    data_sources: NotRequired[list[DataSourceDetailsDict]]
