from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .option_status import OptionStatus, OptionStatusDict
from .snapshot_options import SnapshotOptions, SnapshotOptionsDict


class SnapshotOptionsStatus(SdkBaseModel):
    options: SnapshotOptions = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class SnapshotOptionsStatusDict(TypedDict):
    options: SnapshotOptionsDict
    status: OptionStatusDict
