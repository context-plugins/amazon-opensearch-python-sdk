from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamFederationConfigOptions(SdkBaseModel):
    group_attribute: Optional[str] = Field(default=UNSET, alias="groupAttribute")
    """The group attribute for this IAM federation integration. This attribute is used to map identity provider groups
    to OpenSearch Serverless permissions."""

    user_attribute: Optional[str] = Field(default=UNSET, alias="userAttribute")
    """The user attribute for this IAM federation integration. This attribute is used to identify users in the federated
    authentication process."""


class IamFederationConfigOptionsDict(TypedDict):
    group_attribute: NotRequired[str]
    user_attribute: NotRequired[str]
