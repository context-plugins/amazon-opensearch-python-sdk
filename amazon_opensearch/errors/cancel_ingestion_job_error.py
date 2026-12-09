from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CancelIngestionJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CancelIngestionJobError:
    def map(self, status_code: int, content: bytes) -> CancelIngestionJobErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


cancel_ingestion_job_error_mapper: Final[ErrorMapper[CancelIngestionJobErrorBody]] = _CancelIngestionJobError()
