from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateIngestionJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateIngestionJobError:
    def map(self, status_code: int, content: bytes) -> CreateIngestionJobErrorBody:
        match status_code:
            case 400 | 402 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_ingestion_job_error_mapper: Final[ErrorMapper[CreateIngestionJobErrorBody]] = _CreateIngestionJobError()
