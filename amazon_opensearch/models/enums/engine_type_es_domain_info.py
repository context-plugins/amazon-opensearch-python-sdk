from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineTypeEsDomainInfo(str, Enum):
    """Specifies the EngineType of the domain."""

    OPEN_SEARCH = "OpenSearch"
    ELASTICSEARCH = "Elasticsearch"

    __str__ = str.__str__


EngineTypeEsDomainInfoOrStr: TypeAlias = Annotated[
    EngineTypeEsDomainInfo | str, open_enum_validator(EngineTypeEsDomainInfo)
]
