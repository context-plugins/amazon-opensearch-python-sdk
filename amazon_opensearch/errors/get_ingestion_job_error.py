from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetIngestionJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetIngestionJobError:
    def map(self, status_code: int, content: bytes) -> GetIngestionJobErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_ingestion_job_error_mapper: Final[ErrorMapper[GetIngestionJobErrorBody]] = _GetIngestionJobError()
