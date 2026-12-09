from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineTypeListDomainNames(str, Enum):
    OPEN_SEARCH = "OpenSearch"
    ELASTICSEARCH = "Elasticsearch"

    __str__ = str.__str__


EngineTypeListDomainNamesOrStr: TypeAlias = Annotated[
    EngineTypeListDomainNames | str, open_enum_validator(EngineTypeListDomainNames)
]
