from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CloudWatchDirectQueryDataSource(SdkBaseModel):
    role_arn: str = Field(alias="RoleArn")
    """The unique identifier of the IAM role that grants OpenSearch Service permission to access the specified data
    source."""


class CloudWatchDirectQueryDataSourceDict(TypedDict):
    role_arn: str
