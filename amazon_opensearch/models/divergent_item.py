from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .divergent_field import DivergentField, DivergentFieldDict


class DivergentItem(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the item."""

    fields: Optional[list[DivergentField]] = Field(default=UNSET, alias="Fields")
    """The fields of the item that differ."""


class DivergentItemDict(TypedDict):
    name: NotRequired[str]
    fields: NotRequired[list[DivergentFieldDict]]
