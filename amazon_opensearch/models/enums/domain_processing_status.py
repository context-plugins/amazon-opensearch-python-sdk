from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainProcessingStatus(str, Enum):
    """The status of any changes that are currently in progress for the domain."""

    CREATING = "Creating"
    ACTIVE = "Active"
    MODIFYING = "Modifying"
    UPGRADING_ENGINE_VERSION = "UpgradingEngineVersion"
    UPDATING_SERVICE_SOFTWARE = "UpdatingServiceSoftware"
    ISOLATED = "Isolated"
    DELETING = "Deleting"

    __str__ = str.__str__


DomainProcessingStatusOrStr: TypeAlias = Annotated[
    DomainProcessingStatus | str, open_enum_validator(DomainProcessingStatus)
]
