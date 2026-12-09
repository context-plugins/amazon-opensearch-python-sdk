from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_config import AppConfig, AppConfigDict
from .data_source import DataSource, DataSourceDict
from .iam_identity_center_options_input import IamIdentityCenterOptionsInput, IamIdentityCenterOptionsInputDict
from .tag_model import TagModel, TagModelDict


class OpensearchApplication202111Request(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""

    name: str
    """The unique name of the OpenSearch application. Names must be unique within an Amazon Web Services Region for each
    account."""

    data_sources: Optional[list[DataSource]] = Field(default=UNSET, alias="dataSources")
    """The data sources to link to the OpenSearch application."""

    iam_identity_center_options: Optional[IamIdentityCenterOptionsInput] = Field(
        default=UNSET, alias="iamIdentityCenterOptions"
    )
    app_configs: Optional[list[AppConfig]] = Field(default=UNSET, alias="appConfigs")
    """Configuration settings for the OpenSearch application, including administrative options."""

    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="tagList")
    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used to encrypt the application's data at rest. If provided, the
    application uses your customer-managed key for encryption. If omitted, the application uses an AWS-managed key. The
    KMS key must be in the same region as the application."""


class OpensearchApplication202111RequestDict(TypedDict):
    client_token: NotRequired[str]
    name: str
    data_sources: NotRequired[list[DataSourceDict]]
    iam_identity_center_options: NotRequired[IamIdentityCenterOptionsInputDict]
    app_configs: NotRequired[list[AppConfigDict]]
    tag_list: NotRequired[list[TagModelDict]]
    kms_key_arn: NotRequired[str]
