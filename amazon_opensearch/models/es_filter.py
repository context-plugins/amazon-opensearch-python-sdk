from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsFilter(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Specifies the name of the filter."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """Contains one or more values for the filter."""


class EsFilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[list[str]]
