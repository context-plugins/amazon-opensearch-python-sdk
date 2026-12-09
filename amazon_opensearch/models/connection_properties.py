from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cross_cluster_search_connection_properties import (
    CrossClusterSearchConnectionProperties,
    CrossClusterSearchConnectionPropertiesDict,
)


class ConnectionProperties(SdkBaseModel):
    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """The Endpoint attribute cannot be modified. The endpoint of the remote domain. Applicable for VPC_ENDPOINT
    connection mode."""

    cross_cluster_search: Optional[CrossClusterSearchConnectionProperties] = Field(
        default=UNSET, alias="CrossClusterSearch"
    )


class ConnectionPropertiesDict(TypedDict):
    endpoint: NotRequired[str]
    cross_cluster_search: NotRequired[CrossClusterSearchConnectionPropertiesDict]
