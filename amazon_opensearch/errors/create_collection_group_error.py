from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateCollectionGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateCollectionGroupError:
    def map(self, status_code: int, content: bytes) -> CreateCollectionGroupErrorBody:
        match status_code:
            case 400 | 402 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_collection_group_error_mapper: Final[ErrorMapper[CreateCollectionGroupErrorBody]] = _CreateCollectionGroupError()
