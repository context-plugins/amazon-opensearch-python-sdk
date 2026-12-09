from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PrometheusDirectQueryDataSource(SdkBaseModel):
    role_arn: str = Field(alias="RoleArn")
    """The unique identifier of the IAM role that grants OpenSearch Service permission to access the specified data
    source."""

    workspace_arn: str = Field(alias="WorkspaceArn")
    """The unique identifier of the Amazon Managed Prometheus Workspace that is associated with the specified data
    source."""


class PrometheusDirectQueryDataSourceDict(TypedDict):
    role_arn: str
    workspace_arn: str
