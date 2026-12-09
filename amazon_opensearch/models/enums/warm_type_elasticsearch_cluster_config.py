from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WarmTypeElasticsearchClusterConfig(str, Enum):
    """The instance type for the Elasticsearch cluster's warm nodes."""

    ULTRAWARM1_MEDIUM_ELASTICSEARCH = "ultrawarm1.medium.elasticsearch"
    ULTRAWARM1_LARGE_ELASTICSEARCH = "ultrawarm1.large.elasticsearch"

    __str__ = str.__str__


WarmTypeElasticsearchClusterConfigOrStr: TypeAlias = Annotated[
    WarmTypeElasticsearchClusterConfig | str, open_enum_validator(WarmTypeElasticsearchClusterConfig)
]
