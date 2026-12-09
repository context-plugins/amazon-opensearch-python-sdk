from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchApplicationDetachDataSource202111Request(SdkBaseModel):
    data_source_arn: str = Field(alias="dataSourceArn")


class OpensearchApplicationDetachDataSource202111RequestDict(TypedDict):
    data_source_arn: str
