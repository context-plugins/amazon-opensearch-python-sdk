from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateIngestionStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateIngestionStreamError:
    def map(self, status_code: int, content: bytes) -> CreateIngestionStreamErrorBody:
        match status_code:
            case 400 | 402 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_ingestion_stream_error_mapper: Final[ErrorMapper[CreateIngestionStreamErrorBody]] = _CreateIngestionStreamError()
