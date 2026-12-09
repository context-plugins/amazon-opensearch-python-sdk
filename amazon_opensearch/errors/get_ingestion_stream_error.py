from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetIngestionStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetIngestionStreamError:
    def map(self, status_code: int, content: bytes) -> GetIngestionStreamErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_ingestion_stream_error_mapper: Final[ErrorMapper[GetIngestionStreamErrorBody]] = _GetIngestionStreamError()
