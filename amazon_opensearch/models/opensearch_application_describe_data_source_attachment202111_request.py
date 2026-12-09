from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchApplicationDescribeDataSourceAttachment202111Request(SdkBaseModel):
    data_source_arn: str = Field(alias="dataSourceArn")


class OpensearchApplicationDescribeDataSourceAttachment202111RequestDict(TypedDict):
    data_source_arn: str
