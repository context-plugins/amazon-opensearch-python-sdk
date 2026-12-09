from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteDataSourceResponse(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message associated with deletion of the data source."""


class DeleteDataSourceResponseDict(TypedDict):
    message: NotRequired[str]
