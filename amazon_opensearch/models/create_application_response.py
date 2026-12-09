from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .app_config import AppConfig, AppConfigDict
from .data_source import DataSource, DataSourceDict
from .iam_identity_center_options import IamIdentityCenterOptions, IamIdentityCenterOptionsDict
from .tag_model import TagModel, TagModelDict


class CreateApplicationResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier assigned to the OpenSearch application."""

    name: Optional[str] = UNSET
    """The name of the OpenSearch application."""

    arn: Optional[str] = UNSET
    data_sources: Optional[list[DataSource]] = Field(default=UNSET, alias="dataSources")
    """The data sources linked to the OpenSearch application."""

    iam_identity_center_options: Optional[IamIdentityCenterOptions] = Field(
        default=UNSET, alias="iamIdentityCenterOptions"
    )
    app_configs: Optional[list[AppConfig]] = Field(default=UNSET, alias="appConfigs")
    """Configuration settings for the OpenSearch application, including administrative options."""

    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="tagList")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp indicating when the OpenSearch application was created."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the application's data at rest."""


class CreateApplicationResponseDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    arn: NotRequired[str]
    data_sources: NotRequired[list[DataSourceDict]]
    iam_identity_center_options: NotRequired[IamIdentityCenterOptionsDict]
    app_configs: NotRequired[list[AppConfigDict]]
    tag_list: NotRequired[list[TagModelDict]]
    created_at: NotRequired[RFC3339DateTime]
    kms_key_arn: NotRequired[str]
