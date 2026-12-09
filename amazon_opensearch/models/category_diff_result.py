from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .diff_items import DiffItems, DiffItemsDict
from .enums.status_category_diff_result import StatusCategoryDiffResultOrStr


class CategoryDiffResult(SdkBaseModel):
    status: Optional[StatusCategoryDiffResultOrStr] = Field(default=UNSET, alias="Status")
    """Whether the category was compared successfully. compared means the result is complete; error means the category
    could not be read."""

    in_sync: Optional[int] = Field(default=UNSET, alias="InSync")
    """The number of items that are identical on both domains."""

    source_only: Optional[int] = Field(default=UNSET, alias="SourceOnly")
    """The number of items that exist only on the source domain."""

    target_only: Optional[int] = Field(default=UNSET, alias="TargetOnly")
    """The number of items that exist only on the target domain."""

    diverged: Optional[int] = Field(default=UNSET, alias="Diverged")
    """The number of items that exist on both domains but differ."""

    items: Optional[DiffItems] = Field(default=UNSET, alias="Items")
    truncated: Optional[bool] = Field(default=UNSET, alias="Truncated")
    """Whether Items omits some differences because the category contained more than the response can carry. The counts
    remain complete when this is true."""


class CategoryDiffResultDict(TypedDict):
    status: NotRequired[StatusCategoryDiffResultOrStr]
    in_sync: NotRequired[int]
    source_only: NotRequired[int]
    target_only: NotRequired[int]
    diverged: NotRequired[int]
    items: NotRequired[DiffItemsDict]
    truncated: NotRequired[bool]
