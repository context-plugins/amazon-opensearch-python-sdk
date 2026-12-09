from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .divergent_item import DivergentItem, DivergentItemDict


class DiffItems(SdkBaseModel):
    source_only: Optional[list[str]] = Field(default=UNSET, alias="SourceOnly")
    """The names of items that exist only on the source domain."""

    target_only: Optional[list[str]] = Field(default=UNSET, alias="TargetOnly")
    """The names of items that exist only on the target domain."""

    diverged: Optional[list[DivergentItem]] = Field(default=UNSET, alias="Diverged")
    """The items that exist on both domains but differ, with the diverging fields."""


class DiffItemsDict(TypedDict):
    source_only: NotRequired[list[str]]
    target_only: NotRequired[list[str]]
    diverged: NotRequired[list[DivergentItemDict]]
