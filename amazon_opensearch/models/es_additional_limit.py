from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsAdditionalLimit(SdkBaseModel):
    limit_name: Optional[str] = Field(default=UNSET, alias="LimitName")
    """Name of Additional Limit is specific to a given InstanceType and for each of it's InstanceRole etc. Attributes
    and their details: MaximumNumberOfDataNodesSupported This attribute will be present in Master node only to specify
    how much data nodes upto which given ESPartitionInstanceType can support as master node.
    MaximumNumberOfDataNodesWithoutMasterNode This attribute will be present in Data node only to specify how much data
    nodes of given ESPartitionInstanceType upto which you don't need any master nodes to govern them."""

    limit_values: Optional[list[str]] = Field(default=UNSET, alias="LimitValues")
    """Value for given AdditionalLimit$LimitName ."""


class EsAdditionalLimitDict(TypedDict):
    limit_name: NotRequired[str]
    limit_values: NotRequired[list[str]]
