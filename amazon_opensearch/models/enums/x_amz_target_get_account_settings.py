from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAccountSettings(str, Enum):
    OPEN_SEARCH_SERVERLESS_GET_ACCOUNT_SETTINGS = "OpenSearchServerless.GetAccountSettings"

    __str__ = str.__str__


XAmzTargetGetAccountSettingsOrStr: TypeAlias = Annotated[
    XAmzTargetGetAccountSettings | str, open_enum_validator(XAmzTargetGetAccountSettings)
]
