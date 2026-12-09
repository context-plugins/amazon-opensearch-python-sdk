from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionGetDomainMaintenanceStatusResponse(str, Enum):
    """The action name."""

    REBOOT_NODE = "REBOOT_NODE"
    RESTART_SEARCH_PROCESS = "RESTART_SEARCH_PROCESS"
    RESTART_DASHBOARD = "RESTART_DASHBOARD"

    __str__ = str.__str__


ActionGetDomainMaintenanceStatusResponseOrStr: TypeAlias = Annotated[
    ActionGetDomainMaintenanceStatusResponse | str, open_enum_validator(ActionGetDomainMaintenanceStatusResponse)
]
