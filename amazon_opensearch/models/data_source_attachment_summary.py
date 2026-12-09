from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_data_source_attachment_summary import StatusDataSourceAttachmentSummaryOrStr


class DataSourceAttachmentSummary(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="attachmentId")
    """The unique identifier assigned to the data source attachment."""

    data_source_arn: Optional[str] = Field(default=UNSET, alias="dataSourceArn")
    status: Optional[StatusDataSourceAttachmentSummaryOrStr] = UNSET
    """The current status of the data source attachment. Valid values are PENDING, ATTACHED, and FAILED."""


class DataSourceAttachmentSummaryDict(TypedDict):
    attachment_id: NotRequired[str]
    data_source_arn: NotRequired[str]
    status: NotRequired[StatusDataSourceAttachmentSummaryOrStr]
