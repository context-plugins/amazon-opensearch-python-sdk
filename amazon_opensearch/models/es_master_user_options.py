from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsMasterUserOptions(SdkBaseModel):
    master_user_arn: Optional[str] = Field(default=UNSET, alias="MasterUserARN")
    """ARN for the master user (if IAM is enabled)."""

    master_user_name: Optional[str] = Field(default=UNSET, alias="MasterUserName")
    """The master user's username, which is stored in the Amazon Elasticsearch Service domain's internal database."""

    master_user_password: Optional[str] = Field(default=UNSET, alias="MasterUserPassword")
    """The master user's password, which is stored in the Amazon Elasticsearch Service domain's internal database."""


class EsMasterUserOptionsDict(TypedDict):
    master_user_arn: NotRequired[str]
    master_user_name: NotRequired[str]
    master_user_password: NotRequired[str]
