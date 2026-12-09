from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdditionalLimit(SdkBaseModel):
    limit_name: Optional[str] = Field(default=UNSET, alias="LimitName")
    """MaximumNumberOfDataNodesSupported - This attribute only applies to master nodes and specifies the maximum number
    of data nodes of a given instance type a master node can support. MaximumNumberOfDataNodesWithoutMasterNode - This
    attribute only applies to data nodes and specifies the maximum number of data nodes of a given instance type can
    exist without a master node governing them."""

    limit_values: Optional[list[str]] = Field(default=UNSET, alias="LimitValues")
    """The values of the additional instance type limits."""


class AdditionalLimitDict(TypedDict):
    limit_name: NotRequired[str]
    limit_values: NotRequired[list[str]]
