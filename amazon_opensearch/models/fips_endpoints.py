from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FipsEndpoints(SdkBaseModel):
    collection_endpoint: Optional[str] = Field(default=UNSET, alias="collectionEndpoint")
    """FIPS-compliant collection endpoint used to submit index, search, and data upload requests to an OpenSearch
    Serverless collection. This endpoint uses FIPS 140-3 validated cryptography and is required for federal government
    workloads."""

    dashboard_endpoint: Optional[str] = Field(default=UNSET, alias="dashboardEndpoint")
    """FIPS-compliant endpoint used to access OpenSearch Dashboards. This endpoint uses FIPS 140-3 validated
    cryptography and is required for federal government workloads that need dashboard visualization capabilities."""


class FipsEndpointsDict(TypedDict):
    collection_endpoint: NotRequired[str]
    dashboard_endpoint: NotRequired[str]
