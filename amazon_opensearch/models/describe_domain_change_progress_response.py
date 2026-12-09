from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .change_progress_status_details import ChangeProgressStatusDetails, ChangeProgressStatusDetailsDict


class DescribeDomainChangeProgressResponse(SdkBaseModel):
    change_progress_status: Optional[ChangeProgressStatusDetails] = Field(default=UNSET, alias="ChangeProgressStatus")


class DescribeDomainChangeProgressResponseDict(TypedDict):
    change_progress_status: NotRequired[ChangeProgressStatusDetailsDict]
