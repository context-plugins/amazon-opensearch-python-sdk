from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MasterUserOptions(SdkBaseModel):
    master_user_arn: Optional[str] = Field(default=UNSET, alias="MasterUserARN")
    """Amazon Resource Name (ARN) for the master user. Only specify if InternalUserDatabaseEnabled is false."""

    master_user_name: Optional[str] = Field(default=UNSET, alias="MasterUserName")
    """User name for the master user. Only specify if InternalUserDatabaseEnabled is true."""

    master_user_password: Optional[str] = Field(default=UNSET, alias="MasterUserPassword")
    """Password for the master user. Only specify if InternalUserDatabaseEnabled is true."""


class MasterUserOptionsDict(TypedDict):
    master_user_arn: NotRequired[str]
    master_user_name: NotRequired[str]
    master_user_password: NotRequired[str]
