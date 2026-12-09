from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.internal_exception import InternalException

RemoveTagsErrorBody: TypeAlias = BaseExceptionModel | InternalException | RawError


@dataclass(frozen=True, slots=True)
class _RemoveTagsError:
    def map(self, status_code: int, content: bytes) -> RemoveTagsErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


remove_tags_error_mapper: Final[ErrorMapper[RemoveTagsErrorBody]] = _RemoveTagsError()
