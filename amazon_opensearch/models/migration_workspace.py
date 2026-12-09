from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MigrationWorkspace(SdkBaseModel):
    workspace_id: Optional[str] = Field(default=UNSET, alias="workspaceId")
    """The unique identifier of an existing workspace to use as the migration target. Specify either this parameter or
    createWorkspace."""

    create_workspace: Optional[bool] = Field(default=UNSET, alias="createWorkspace")
    """Specifies whether to create a new workspace as the migration target. If true, you must also specify name."""

    name: Optional[str] = UNSET
    """The name of the new workspace to create. Required when createWorkspace is true."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the new workspace to create."""


class MigrationWorkspaceDict(TypedDict):
    workspace_id: NotRequired[str]
    create_workspace: NotRequired[bool]
    name: NotRequired[str]
    type_: NotRequired[str]
