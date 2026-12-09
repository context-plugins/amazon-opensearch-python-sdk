from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClusterHealth(str, Enum):
    """The current health status of your cluster. Red - At least one primary shard is not allocated to any node. Yellow
    - All primary shards are allocated to nodes, but some replicas aren’t. Green - All primary shards and their replicas
    are allocated to nodes. NotAvailable - Unable to retrieve cluster health."""

    RED = "Red"
    YELLOW = "Yellow"
    GREEN = "Green"
    NOT_AVAILABLE = "NotAvailable"

    __str__ = str.__str__


ClusterHealthOrStr: TypeAlias = Annotated[ClusterHealth | str, open_enum_validator(ClusterHealth)]
