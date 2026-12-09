from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListIngestionStreamsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListIngestionStreamsError:
    def map(self, status_code: int, content: bytes) -> ListIngestionStreamsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_ingestion_streams_error_mapper: Final[ErrorMapper[ListIngestionStreamsErrorBody]] = _ListIngestionStreamsError()
