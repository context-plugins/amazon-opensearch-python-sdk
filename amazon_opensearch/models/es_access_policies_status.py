from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .es_option_status import EsOptionStatus, EsOptionStatusDict


class EsAccessPoliciesStatus(SdkBaseModel):
    options: str = Field(alias="Options")
    """The access policy configured for the Elasticsearch domain. Access policies may be resource-based, IP-based, or
    IAM-based. See Configuring Access Policiesfor more information."""

    status: EsOptionStatus = Field(alias="Status")


class EsAccessPoliciesStatusDict(TypedDict):
    options: str
    status: EsOptionStatusDict
