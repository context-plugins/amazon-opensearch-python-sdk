from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateCollectionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateCollectionError:
    def map(self, status_code: int, content: bytes) -> UpdateCollectionErrorBody:
        match status_code:
            case 400 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_collection_error_mapper: Final[ErrorMapper[UpdateCollectionErrorBody]] = _UpdateCollectionError()
