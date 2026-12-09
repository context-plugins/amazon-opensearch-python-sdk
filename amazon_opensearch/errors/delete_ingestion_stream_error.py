from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteIngestionStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteIngestionStreamError:
    def map(self, status_code: int, content: bytes) -> DeleteIngestionStreamErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_ingestion_stream_error_mapper: Final[ErrorMapper[DeleteIngestionStreamErrorBody]] = _DeleteIngestionStreamError()
