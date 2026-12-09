from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListIngestionJobs(str, Enum):
    OPEN_SEARCH_SERVERLESS_LIST_INGESTION_JOBS = "OpenSearchServerless.ListIngestionJobs"

    __str__ = str.__str__


XAmzTargetListIngestionJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListIngestionJobs | str, open_enum_validator(XAmzTargetListIngestionJobs)
]
