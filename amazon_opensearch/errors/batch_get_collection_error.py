from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetCollectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetCollectionError:
    def map(self, status_code: int, content: bytes) -> BatchGetCollectionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_collection_error_mapper: Final[ErrorMapper[BatchGetCollectionErrorBody]] = _BatchGetCollectionError()
