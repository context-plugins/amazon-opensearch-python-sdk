from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateIngestionJob(str, Enum):
    OPEN_SEARCH_SERVERLESS_CREATE_INGESTION_JOB = "OpenSearchServerless.CreateIngestionJob"

    __str__ = str.__str__


XAmzTargetCreateIngestionJobOrStr: TypeAlias = Annotated[
    XAmzTargetCreateIngestionJob | str, open_enum_validator(XAmzTargetCreateIngestionJob)
]
