from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAmazonOpenSearchServiceOperationsApi(str, Enum):
    """The name of the action."""

    REBOOT_NODE = "REBOOT_NODE"
    RESTART_SEARCH_PROCESS = "RESTART_SEARCH_PROCESS"
    RESTART_DASHBOARD = "RESTART_DASHBOARD"

    __str__ = str.__str__


ActionAmazonOpenSearchServiceOperationsApiOrStr: TypeAlias = Annotated[
    ActionAmazonOpenSearchServiceOperationsApi | str, open_enum_validator(ActionAmazonOpenSearchServiceOperationsApi)
]
