from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartMigrationResponse(SdkBaseModel):
    migration_id: Optional[str] = Field(default=UNSET, alias="migrationId")
    """The unique identifier of the migration job."""

    status: Optional[str] = UNSET
    """The initial status of the migration job. The status is PENDING when a migration is first created."""


class StartMigrationResponseDict(TypedDict):
    migration_id: NotRequired[str]
    status: NotRequired[str]
