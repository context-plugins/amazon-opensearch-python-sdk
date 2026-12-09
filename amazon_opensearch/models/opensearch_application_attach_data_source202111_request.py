from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workspace_configuration_input import WorkspaceConfigurationInput, WorkspaceConfigurationInputDict


class OpensearchApplicationAttachDataSource202111Request(SdkBaseModel):
    data_source_arn: str = Field(alias="dataSourceArn")
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")
    """The identifier of an existing workspace to update with the new data source. Mutually exclusive with
    workspaceConfiguration."""

    workspace_configuration: Optional[WorkspaceConfigurationInput] = Field(
        default=UNSET, alias="workspaceConfiguration"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. If you retry a request with the same
    client token and the same parameters, the retry succeeds without performing any further actions."""


class OpensearchApplicationAttachDataSource202111RequestDict(TypedDict):
    data_source_arn: str
    workspace_id: NotRequired[str]
    workspace_configuration: NotRequired[WorkspaceConfigurationInputDict]
    client_token: NotRequired[str]
