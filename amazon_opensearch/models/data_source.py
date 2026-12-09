from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataSource(SdkBaseModel):
    data_source_arn: Optional[str] = Field(default=UNSET, alias="dataSourceArn")
    data_source_description: Optional[str] = Field(default=UNSET, alias="dataSourceDescription")
    """Detailed description of a data source."""

    iam_role_for_data_source_arn: Optional[str] = Field(default=UNSET, alias="iamRoleForDataSourceArn")
    """The ARN of the IAM role to be used for cross account/region data source association."""


class DataSourceDict(TypedDict):
    data_source_arn: NotRequired[str]
    data_source_description: NotRequired[str]
    iam_role_for_data_source_arn: NotRequired[str]
