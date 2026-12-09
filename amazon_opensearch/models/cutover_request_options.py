from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.target_cutover_request_options import TargetCutoverRequestOptionsOrStr


class CutoverRequestOptions(SdkBaseModel):
    target: TargetCutoverRequestOptionsOrStr = Field(alias="Target")
    """The cluster to cut over to. ClonedCluster makes the cloned cluster serve the domain. PrimaryCluster keeps the
    primary cluster and ends the upgrade."""


class CutoverRequestOptionsDict(TypedDict):
    target: TargetCutoverRequestOptionsOrStr
