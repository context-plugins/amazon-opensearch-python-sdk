from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_config import DomainConfig, DomainConfigDict
from .dry_run_progress_status import DryRunProgressStatus, DryRunProgressStatusDict
from .dry_run_results import DryRunResults, DryRunResultsDict


class UpdateDomainConfigResponse(SdkBaseModel):
    domain_config: DomainConfig = Field(alias="DomainConfig")
    dry_run_results: Optional[DryRunResults] = Field(default=UNSET, alias="DryRunResults")
    dry_run_progress_status: Optional[DryRunProgressStatus] = Field(default=UNSET, alias="DryRunProgressStatus")


class UpdateDomainConfigResponseDict(TypedDict):
    domain_config: DomainConfigDict
    dry_run_results: NotRequired[DryRunResultsDict]
    dry_run_progress_status: NotRequired[DryRunProgressStatusDict]
