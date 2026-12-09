from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WorkspaceConfigurationInput(SdkBaseModel):
    name: str
    """The name of the workspace to create. Must be between 1 and 40 characters and can contain alphanumeric characters,
    parentheses, brackets, hyphens, underscores, and spaces."""

    workspace_type: str = Field(alias="workspaceType")
    """The type of workspace to create, which determines the use-case features enabled for the workspace. Valid values
    are OBSERVABILITY, SECURITY_ANALYTICS, and SEARCH."""


class WorkspaceConfigurationInputDict(TypedDict):
    name: str
    workspace_type: str
