from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonOpenSearchServiceDataSourceApi(str, Enum):
    """The status of the data source."""

    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusAmazonOpenSearchServiceDataSourceApiOrStr: TypeAlias = Annotated[
    StatusAmazonOpenSearchServiceDataSourceApi | str, open_enum_validator(StatusAmazonOpenSearchServiceDataSourceApi)
]
