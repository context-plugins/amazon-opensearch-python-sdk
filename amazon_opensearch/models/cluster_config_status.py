from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cluster_config import ClusterConfig, ClusterConfigDict
from .option_status import OptionStatus, OptionStatusDict


class ClusterConfigStatus(SdkBaseModel):
    options: ClusterConfig = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class ClusterConfigStatusDict(TypedDict):
    options: ClusterConfigDict
    status: OptionStatusDict
