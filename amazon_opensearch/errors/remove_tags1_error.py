from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.internal_exception import InternalException

RemoveTags1ErrorBody: TypeAlias = BaseExceptionModel | InternalException | RawError


@dataclass(frozen=True, slots=True)
class _RemoveTags1Error:
    def map(self, status_code: int, content: bytes) -> RemoveTags1ErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


remove_tags1_error_mapper: Final[ErrorMapper[RemoveTags1ErrorBody]] = _RemoveTags1Error()
