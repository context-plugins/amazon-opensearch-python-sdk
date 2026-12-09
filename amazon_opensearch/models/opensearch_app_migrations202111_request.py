from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .migration_options import MigrationOptions, MigrationOptionsDict


class OpensearchAppMigrations202111Request(SdkBaseModel):
    application_id: str = Field(alias="applicationId")
    """The unique identifier of the OpenSearch application to migrate saved objects into."""

    migration_options: MigrationOptions = Field(alias="migrationOptions")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, Amazon OpenSearch Service ignores the request but does not return an error."""


class OpensearchAppMigrations202111RequestDict(TypedDict):
    application_id: str
    migration_options: MigrationOptionsDict
    client_token: NotRequired[str]
