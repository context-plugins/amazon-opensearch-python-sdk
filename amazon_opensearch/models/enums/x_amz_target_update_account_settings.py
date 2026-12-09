from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAccountSettings(str, Enum):
    OPEN_SEARCH_SERVERLESS_UPDATE_ACCOUNT_SETTINGS = "OpenSearchServerless.UpdateAccountSettings"

    __str__ = str.__str__


XAmzTargetUpdateAccountSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAccountSettings | str, open_enum_validator(XAmzTargetUpdateAccountSettings)
]
