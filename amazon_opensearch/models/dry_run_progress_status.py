from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_failure import ValidationFailure, ValidationFailureDict


class DryRunProgressStatus(SdkBaseModel):
    dry_run_id: str = Field(alias="DryRunId")
    """The unique identifier of the dry run."""

    dry_run_status: str = Field(alias="DryRunStatus")
    """The current status of the dry run."""

    creation_date: str = Field(alias="CreationDate")
    """The timestamp when the dry run was initiated."""

    update_date: str = Field(alias="UpdateDate")
    """The timestamp when the dry run was last updated."""

    validation_failures: Optional[list[ValidationFailure]] = Field(default=UNSET, alias="ValidationFailures")
    """The validation failures that occurred as a result of the dry run."""

    accepted_warnings: Optional[list[str]] = Field(default=UNSET, alias="AcceptedWarnings")
    """The list of advisory warning codes that were accepted for the configuration change."""


class DryRunProgressStatusDict(TypedDict):
    dry_run_id: str
    dry_run_status: str
    creation_date: str
    update_date: str
    validation_failures: NotRequired[list[ValidationFailureDict]]
    accepted_warnings: NotRequired[list[str]]
