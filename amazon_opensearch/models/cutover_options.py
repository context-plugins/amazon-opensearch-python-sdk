from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_cutover_options import StatusCutoverOptionsOrStr
from .enums.target import TargetOrStr


class CutoverOptions(SdkBaseModel):
    target: TargetOrStr = Field(alias="Target")
    """The cluster that the domain is cutting over to."""

    status: StatusCutoverOptionsOrStr = Field(alias="Status")
    """The status of the cutover."""


class CutoverOptionsDict(TypedDict):
    target: TargetOrStr
    status: StatusCutoverOptionsOrStr
