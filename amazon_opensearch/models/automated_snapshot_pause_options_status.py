from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_snapshot_pause_options import AutomatedSnapshotPauseOptions, AutomatedSnapshotPauseOptionsDict
from .option_status import OptionStatus, OptionStatusDict


class AutomatedSnapshotPauseOptionsStatus(SdkBaseModel):
    options: AutomatedSnapshotPauseOptions = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class AutomatedSnapshotPauseOptionsStatusDict(TypedDict):
    options: AutomatedSnapshotPauseOptionsDict
    status: OptionStatusDict
