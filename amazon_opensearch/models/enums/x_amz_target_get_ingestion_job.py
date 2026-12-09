from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetIngestionJob(str, Enum):
    OPEN_SEARCH_SERVERLESS_GET_INGESTION_JOB = "OpenSearchServerless.GetIngestionJob"

    __str__ = str.__str__


XAmzTargetGetIngestionJobOrStr: TypeAlias = Annotated[
    XAmzTargetGetIngestionJob | str, open_enum_validator(XAmzTargetGetIngestionJob)
]
