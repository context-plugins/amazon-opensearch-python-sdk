from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteCollectionGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteCollectionGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteCollectionGroupErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_collection_group_error_mapper: Final[ErrorMapper[DeleteCollectionGroupErrorBody]] = _DeleteCollectionGroupError()
