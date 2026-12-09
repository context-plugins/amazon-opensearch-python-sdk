from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddDataSourceResponse(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message associated with creation of the data source."""


class AddDataSourceResponseDict(TypedDict):
    message: NotRequired[str]
