from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cancelled_change_property import CancelledChangeProperty, CancelledChangePropertyDict


class CancelDomainConfigChangeResponse(SdkBaseModel):
    cancelled_change_ids: Optional[list[str]] = Field(default=UNSET, alias="CancelledChangeIds")
    """The unique identifiers of the changes that were cancelled."""

    cancelled_change_properties: Optional[list[CancelledChangeProperty]] = Field(
        default=UNSET, alias="CancelledChangeProperties"
    )
    """The domain change properties that were cancelled."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Whether or not the request was a dry run. If True, the changes were not actually cancelled."""


class CancelDomainConfigChangeResponseDict(TypedDict):
    cancelled_change_ids: NotRequired[list[str]]
    cancelled_change_properties: NotRequired[list[CancelledChangePropertyDict]]
    dry_run: NotRequired[bool]
