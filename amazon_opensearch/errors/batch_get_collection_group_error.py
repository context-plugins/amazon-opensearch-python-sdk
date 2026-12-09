from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetCollectionGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetCollectionGroupError:
    def map(self, status_code: int, content: bytes) -> BatchGetCollectionGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_collection_group_error_mapper: Final[
    ErrorMapper[BatchGetCollectionGroupErrorBody]
] = _BatchGetCollectionGroupError()
