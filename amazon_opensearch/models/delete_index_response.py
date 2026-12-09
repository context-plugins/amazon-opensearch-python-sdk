from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_index_response import StatusDeleteIndexResponseOrStr


class DeleteIndexResponse(SdkBaseModel):
    status: StatusDeleteIndexResponseOrStr = Field(alias="Status")
    """The status of the index deletion operation."""


class DeleteIndexResponseDict(TypedDict):
    status: StatusDeleteIndexResponseOrStr
