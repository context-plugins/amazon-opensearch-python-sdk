from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_type import DataSourceType, DataSourceTypeDict


class OpensearchDomainDataSource202111Request(SdkBaseModel):
    name: str = Field(alias="Name")
    """A name for the data source."""

    data_source_type: DataSourceType = Field(alias="DataSourceType")
    """Exactly one member is set."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the data source."""


class OpensearchDomainDataSource202111RequestDict(TypedDict):
    name: str
    data_source_type: DataSourceTypeDict
    description: NotRequired[str]
