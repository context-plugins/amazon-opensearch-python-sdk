from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonOpenSearchServiceIngestionStreamApi(str, Enum):
    OPEN_SEARCH_SERVERLESS_CREATE_INGESTION_STREAM = "OpenSearchServerless.CreateIngestionStream"

    __str__ = str.__str__


XAmzTargetAmazonOpenSearchServiceIngestionStreamApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonOpenSearchServiceIngestionStreamApi | str,
    open_enum_validator(XAmzTargetAmazonOpenSearchServiceIngestionStreamApi),
]
