from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EngineType(str, Enum):
    """The type of search engine that the domain is running.OpenSearch for an OpenSearch engine, or Elasticsearch for a
    legacy Elasticsearch OSS engine."""

    OPEN_SEARCH = "OpenSearch"
    ELASTICSEARCH = "Elasticsearch"

    __str__ = str.__str__


EngineTypeOrStr: TypeAlias = Annotated[EngineType | str, open_enum_validator(EngineType)]
