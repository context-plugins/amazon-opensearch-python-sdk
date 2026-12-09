from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_open_search_service_operations_api import StatusAmazonOpenSearchServiceOperationsApiOrStr


class AttachDataSourceResponse(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="attachmentId")
    """The unique identifier assigned to the data source attachment."""

    id: Optional[str] = UNSET
    """The unique identifier of the OpenSearch application."""

    arn: Optional[str] = UNSET
    data_source_arn: Optional[str] = Field(default=UNSET, alias="dataSourceArn")
    status: Optional[StatusAmazonOpenSearchServiceOperationsApiOrStr] = UNSET
    """The status of the data source attachment. Valid values are PENDING (waiting for resources to become active),
    ATTACHED (successfully attached), and FAILED (attachment timed out or encountered a non-retryable error)."""


class AttachDataSourceResponseDict(TypedDict):
    attachment_id: NotRequired[str]
    id: NotRequired[str]
    arn: NotRequired[str]
    data_source_arn: NotRequired[str]
    status: NotRequired[StatusAmazonOpenSearchServiceOperationsApiOrStr]
