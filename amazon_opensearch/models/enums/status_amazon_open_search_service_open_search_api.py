from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonOpenSearchServiceOpenSearchApi(str, Enum):
    """The current status of an OpenSearch application. Possible values: CREATING, UPDATING, DELETING, FAILED, ACTIVE,
    and DELETED."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonOpenSearchServiceOpenSearchApiOrStr: TypeAlias = Annotated[
    StatusAmazonOpenSearchServiceOpenSearchApi | str, open_enum_validator(StatusAmazonOpenSearchServiceOpenSearchApi)
]
