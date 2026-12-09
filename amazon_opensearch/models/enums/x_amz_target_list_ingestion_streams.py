from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListIngestionStreams(str, Enum):
    OPEN_SEARCH_SERVERLESS_LIST_INGESTION_STREAMS = "OpenSearchServerless.ListIngestionStreams"

    __str__ = str.__str__


XAmzTargetListIngestionStreamsOrStr: TypeAlias = Annotated[
    XAmzTargetListIngestionStreams | str, open_enum_validator(XAmzTargetListIngestionStreams)
]
