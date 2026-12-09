from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_open_search_service_open_search_api import StatusAmazonOpenSearchServiceOpenSearchApiOrStr


class ApplicationSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of an OpenSearch application."""

    arn: Optional[str] = UNSET
    name: Optional[str] = UNSET
    """The name of an OpenSearch application."""

    endpoint: Optional[str] = UNSET
    """The endpoint URL of an OpenSearch application."""

    status: Optional[StatusAmazonOpenSearchServiceOpenSearchApiOrStr] = UNSET
    """The current status of an OpenSearch application. Possible values: CREATING, UPDATING, DELETING, FAILED, ACTIVE,
    and DELETED."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when an OpenSearch application was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp of the last update to an OpenSearch application."""


class ApplicationSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    endpoint: NotRequired[str]
    status: NotRequired[StatusAmazonOpenSearchServiceOpenSearchApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
