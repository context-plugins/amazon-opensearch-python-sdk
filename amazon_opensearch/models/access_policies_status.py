from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .option_status import OptionStatus, OptionStatusDict


class AccessPoliciesStatus(SdkBaseModel):
    options: str = Field(alias="Options")
    """The access policy configured for the domain. Access policies can be resource-based, IP-based, or IAM-based. For
    more information, see Configuring access policies."""

    status: OptionStatus = Field(alias="Status")


class AccessPoliciesStatusDict(TypedDict):
    options: str
    status: OptionStatusDict
