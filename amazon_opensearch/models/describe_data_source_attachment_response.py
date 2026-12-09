from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_describe_data_source_attachment_response import StatusDescribeDataSourceAttachmentResponseOrStr


class DescribeDataSourceAttachmentResponse(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="attachmentId")
    """The unique identifier assigned to the data source attachment."""

    id: Optional[str] = UNSET
    """The unique identifier of the OpenSearch application."""

    arn: Optional[str] = UNSET
    data_source_arn: Optional[str] = Field(default=UNSET, alias="dataSourceArn")
    status: Optional[StatusDescribeDataSourceAttachmentResponseOrStr] = UNSET
    """The status of the data source attachment. Valid values are PENDING, ATTACHED, and FAILED."""


class DescribeDataSourceAttachmentResponseDict(TypedDict):
    attachment_id: NotRequired[str]
    id: NotRequired[str]
    arn: NotRequired[str]
    data_source_arn: NotRequired[str]
    status: NotRequired[StatusDescribeDataSourceAttachmentResponseOrStr]
