from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .migration_summary import MigrationSummary, MigrationSummaryDict


class ListMigrationsResponse(SdkBaseModel):
    migrations: Optional[list[MigrationSummary]] = UNSET
    """A list of migration job summaries for the specified application."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use in a subsequent call to retrieve the next set of results."""


class ListMigrationsResponseDict(TypedDict):
    migrations: NotRequired[list[MigrationSummaryDict]]
    next_token: NotRequired[str]
