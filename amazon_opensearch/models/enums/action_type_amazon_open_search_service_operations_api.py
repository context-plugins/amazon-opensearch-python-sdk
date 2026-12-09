from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionTypeAmazonOpenSearchServiceOperationsApi(str, Enum):
    """The type of action to reschedule. Can be one of SERVICE_SOFTWARE_UPDATE, JVM_HEAP_SIZE_TUNING, or
    JVM_YOUNG_GEN_TUNING. To retrieve this value, send a ListScheduledActions request."""

    SERVICE_SOFTWARE_UPDATE = "SERVICE_SOFTWARE_UPDATE"
    JVM_HEAP_SIZE_TUNING = "JVM_HEAP_SIZE_TUNING"
    JVM_YOUNG_GEN_TUNING = "JVM_YOUNG_GEN_TUNING"

    __str__ = str.__str__


ActionTypeAmazonOpenSearchServiceOperationsApiOrStr: TypeAlias = Annotated[
    ActionTypeAmazonOpenSearchServiceOperationsApi | str,
    open_enum_validator(ActionTypeAmazonOpenSearchServiceOperationsApi),
]
