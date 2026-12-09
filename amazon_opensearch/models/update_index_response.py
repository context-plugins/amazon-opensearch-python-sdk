from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_update_index_response import StatusUpdateIndexResponseOrStr


class UpdateIndexResponse(SdkBaseModel):
    status: StatusUpdateIndexResponseOrStr = Field(alias="Status")
    """The status of the index update operation."""


class UpdateIndexResponseDict(TypedDict):
    status: StatusUpdateIndexResponseOrStr
