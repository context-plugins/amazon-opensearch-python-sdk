from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .app_config import AppConfig, AppConfigDict
from .data_source import DataSource, DataSourceDict
from .enums.status_get_application_response import StatusGetApplicationResponseOrStr
from .iam_identity_center_options import IamIdentityCenterOptions, IamIdentityCenterOptionsDict


class GetApplicationResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the OpenSearch application."""

    arn: Optional[str] = UNSET
    name: Optional[str] = UNSET
    """The name of the OpenSearch application."""

    endpoint: Optional[str] = UNSET
    """The endpoint URL of the OpenSearch application."""

    status: Optional[StatusGetApplicationResponseOrStr] = UNSET
    """The current status of the OpenSearch application. Possible values: CREATING, UPDATING, DELETING, FAILED, ACTIVE,
    and DELETED."""

    iam_identity_center_options: Optional[IamIdentityCenterOptions] = Field(
        default=UNSET, alias="iamIdentityCenterOptions"
    )
    data_sources: Optional[list[DataSource]] = Field(default=UNSET, alias="dataSources")
    """The data sources associated with the OpenSearch application."""

    app_configs: Optional[list[AppConfig]] = Field(default=UNSET, alias="appConfigs")
    """The configuration settings of the OpenSearch application."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the OpenSearch application was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp of the last update to the OpenSearch application."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the application's data at rest."""


class GetApplicationResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    endpoint: NotRequired[str]
    status: NotRequired[StatusGetApplicationResponseOrStr]
    iam_identity_center_options: NotRequired[IamIdentityCenterOptionsDict]
    data_sources: NotRequired[list[DataSourceDict]]
    app_configs: NotRequired[list[AppConfigDict]]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    kms_key_arn: NotRequired[str]
