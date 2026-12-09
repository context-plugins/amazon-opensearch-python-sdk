from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .change_progress_status import ChangeProgressStatus, ChangeProgressStatusDict


class GetPipelineChangeProgressResponse(SdkBaseModel):
    change_progress_statuses: Optional[list[ChangeProgressStatus]] = Field(
        default=UNSET, alias="ChangeProgressStatuses"
    )
    """The current status of the change happening on the pipeline."""


class GetPipelineChangeProgressResponseDict(TypedDict):
    change_progress_statuses: NotRequired[list[ChangeProgressStatusDict]]
