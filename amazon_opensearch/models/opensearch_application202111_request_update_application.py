from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_config import AppConfig, AppConfigDict
from .data_source import DataSource, DataSourceDict
from .iam_identity_center_options_input import IamIdentityCenterOptionsInput, IamIdentityCenterOptionsInputDict


class OpensearchApplication202111RequestUpdateApplication(SdkBaseModel):
    data_sources: Optional[list[DataSource]] = Field(default=UNSET, alias="dataSources")
    """The data sources to associate with the OpenSearch application."""

    app_configs: Optional[list[AppConfig]] = Field(default=UNSET, alias="appConfigs")
    """The configuration settings to modify for the OpenSearch application."""

    iam_identity_center_options: Optional[IamIdentityCenterOptionsInput] = Field(
        default=UNSET, alias="iamIdentityCenterOptions"
    )


class OpensearchApplication202111RequestUpdateApplicationDict(TypedDict):
    data_sources: NotRequired[list[DataSourceDict]]
    app_configs: NotRequired[list[AppConfigDict]]
    iam_identity_center_options: NotRequired[IamIdentityCenterOptionsInputDict]
