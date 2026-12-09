from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_options import ExportOptions, ExportOptionsDict
from .migration_source import MigrationSource, MigrationSourceDict
from .migration_workspace import MigrationWorkspace, MigrationWorkspaceDict


class MigrationOptions(SdkBaseModel):
    source: MigrationSource
    workspace: MigrationWorkspace
    export_options: Optional[ExportOptions] = Field(default=UNSET, alias="exportOptions")
    conflict_resolution: Optional[str] = Field(default=UNSET, alias="conflictResolution")
    """The strategy for resolving conflicts when saved objects already exist in the target workspace. Valid values are
    CREATE_NEW_COPIES, which creates new objects with unique IDs, and overwrite, which replaces existing objects."""


class MigrationOptionsDict(TypedDict):
    source: MigrationSourceDict
    workspace: MigrationWorkspaceDict
    export_options: NotRequired[ExportOptionsDict]
    conflict_resolution: NotRequired[str]
