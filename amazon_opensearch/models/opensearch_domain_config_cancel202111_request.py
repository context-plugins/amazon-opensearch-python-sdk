from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpensearchDomainConfigCancel202111Request(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """When set to True, returns the list of change IDs and properties that will be cancelled without actually
    cancelling the change."""


class OpensearchDomainConfigCancel202111RequestDict(TypedDict):
    dry_run: NotRequired[bool]
