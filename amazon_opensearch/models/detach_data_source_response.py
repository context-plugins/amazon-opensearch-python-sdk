from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetachDataSourceResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the OpenSearch application."""

    arn: Optional[str] = UNSET
    data_source_arn: Optional[str] = Field(default=UNSET, alias="dataSourceArn")


class DetachDataSourceResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    data_source_arn: NotRequired[str]
