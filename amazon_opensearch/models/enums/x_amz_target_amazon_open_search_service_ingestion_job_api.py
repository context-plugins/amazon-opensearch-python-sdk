from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonOpenSearchServiceIngestionJobApi(str, Enum):
    OPEN_SEARCH_SERVERLESS_CANCEL_INGESTION_JOB = "OpenSearchServerless.CancelIngestionJob"

    __str__ = str.__str__


XAmzTargetAmazonOpenSearchServiceIngestionJobApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonOpenSearchServiceIngestionJobApi | str,
    open_enum_validator(XAmzTargetAmazonOpenSearchServiceIngestionJobApi),
]
