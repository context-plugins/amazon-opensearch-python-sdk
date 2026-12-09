from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_type import DataSourceType, DataSourceTypeDict
from .enums.status_opensearch_domain_data_source202111_request import StatusOpensearchDomainDataSource202111RequestOrStr


class OpensearchDomainDataSource202111RequestUpdateDataSource(SdkBaseModel):
    data_source_type: DataSourceType = Field(alias="DataSourceType")
    """Exactly one member is set."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description of the data source."""

    status: Optional[StatusOpensearchDomainDataSource202111RequestOrStr] = Field(default=UNSET, alias="Status")
    """The status of the data source update."""


class OpensearchDomainDataSource202111RequestUpdateDataSourceDict(TypedDict):
    data_source_type: DataSourceTypeDict
    description: NotRequired[str]
    status: NotRequired[StatusOpensearchDomainDataSource202111RequestOrStr]
