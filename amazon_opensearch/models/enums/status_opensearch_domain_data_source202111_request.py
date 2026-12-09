from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusOpensearchDomainDataSource202111Request(str, Enum):
    """The status of the data source update."""

    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusOpensearchDomainDataSource202111RequestOrStr: TypeAlias = Annotated[
    StatusOpensearchDomainDataSource202111Request | str,
    open_enum_validator(StatusOpensearchDomainDataSource202111Request),
]
