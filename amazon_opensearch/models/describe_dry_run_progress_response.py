from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_status import DomainStatus, DomainStatusDict
from .dry_run_progress_status import DryRunProgressStatus, DryRunProgressStatusDict
from .dry_run_results import DryRunResults, DryRunResultsDict


class DescribeDryRunProgressResponse(SdkBaseModel):
    dry_run_progress_status: Optional[DryRunProgressStatus] = Field(default=UNSET, alias="DryRunProgressStatus")
    dry_run_config: Optional[DomainStatus] = Field(default=UNSET, alias="DryRunConfig")
    dry_run_results: Optional[DryRunResults] = Field(default=UNSET, alias="DryRunResults")


class DescribeDryRunProgressResponseDict(TypedDict):
    dry_run_progress_status: NotRequired[DryRunProgressStatusDict]
    dry_run_config: NotRequired[DomainStatusDict]
    dry_run_results: NotRequired[DryRunResultsDict]
