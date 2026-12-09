from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateEsOptionStatus(str, Enum):
    """Provides the OptionState for the Elasticsearch domain."""

    REQUIRES_INDEX_DOCUMENTS = "RequiresIndexDocuments"
    PROCESSING = "Processing"
    ACTIVE = "Active"

    __str__ = str.__str__


StateEsOptionStatusOrStr: TypeAlias = Annotated[StateEsOptionStatus | str, open_enum_validator(StateEsOptionStatus)]
