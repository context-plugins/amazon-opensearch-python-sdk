from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .app_config import AppConfig, AppConfigDict
from .data_source import DataSource, DataSourceDict
from .iam_identity_center_options import IamIdentityCenterOptions, IamIdentityCenterOptionsDict


class UpdateApplicationResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the updated OpenSearch application."""

    name: Optional[str] = UNSET
    """The name of the updated OpenSearch application."""

    arn: Optional[str] = UNSET
    data_sources: Optional[list[DataSource]] = Field(default=UNSET, alias="dataSources")
    """The data sources associated with the updated OpenSearch application."""

    iam_identity_center_options: Optional[IamIdentityCenterOptions] = Field(
        default=UNSET, alias="iamIdentityCenterOptions"
    )
    app_configs: Optional[list[AppConfig]] = Field(default=UNSET, alias="appConfigs")
    """The configuration settings for the updated OpenSearch application."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the OpenSearch application was originally created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp when the OpenSearch application was last updated."""


class UpdateApplicationResponseDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
    data_sources: NotRequired[list[DataSourceDict]]
    iam_identity_center_options: NotRequired[IamIdentityCenterOptionsDict]
    app_configs: NotRequired[list[AppConfigDict]]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
