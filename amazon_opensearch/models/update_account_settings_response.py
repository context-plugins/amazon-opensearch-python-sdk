from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_settings_detail import AccountSettingsDetail, AccountSettingsDetailDict


class UpdateAccountSettingsResponse(SdkBaseModel):
    account_settings_detail: Optional[AccountSettingsDetail] = Field(default=UNSET, alias="accountSettingsDetail")


class UpdateAccountSettingsResponseDict(TypedDict):
    account_settings_detail: NotRequired[AccountSettingsDetailDict]
