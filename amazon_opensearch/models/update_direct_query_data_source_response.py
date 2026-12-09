from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateDirectQueryDataSourceResponse(SdkBaseModel):
    data_source_arn: Optional[str] = Field(default=UNSET, alias="DataSourceArn")
    """The unique, system-generated identifier that represents the data source."""


class UpdateDirectQueryDataSourceResponseDict(TypedDict):
    data_source_arn: NotRequired[str]
