from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .migration_error import MigrationError, MigrationErrorDict
from .migration_source import MigrationSource, MigrationSourceDict


class GetMigrationResponse(SdkBaseModel):
    migration_id: Optional[str] = Field(default=UNSET, alias="migrationId")
    """The unique identifier of the migration job."""

    status: Optional[str] = UNSET
    """The current status of the migration job. Valid values are PENDING, IN_PROGRESS, SUCCEEDED, and FAILED."""

    application_id: Optional[str] = Field(default=UNSET, alias="applicationId")
    """The unique identifier of the OpenSearch application associated with the migration."""

    source: Optional[MigrationSource] = UNSET
    exported_count: Optional[int] = Field(default=UNSET, alias="exportedCount")
    """The number of saved objects exported from the source data source."""

    imported_count: Optional[int] = Field(default=UNSET, alias="importedCount")
    """The number of saved objects successfully imported into the target workspace."""

    error: Optional[MigrationError] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time when the migration job was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time when the migration job was last updated."""


class GetMigrationResponseDict(TypedDict):
    migration_id: NotRequired[str]
    status: NotRequired[str]
    application_id: NotRequired[str]
    source: NotRequired[MigrationSourceDict]
    exported_count: NotRequired[int]
    imported_count: NotRequired[int]
    error: NotRequired[MigrationErrorDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
