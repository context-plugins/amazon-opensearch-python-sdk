from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.internal_exception import InternalException
from ..models.limit_exceeded_exception import LimitExceededException

AddTagsErrorBody: TypeAlias = BaseExceptionModel | LimitExceededException | InternalException | RawError


@dataclass(frozen=True, slots=True)
class _AddTagsError:
    def map(self, status_code: int, content: bytes) -> AddTagsErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 409:
                return decode_json[LimitExceededException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


add_tags_error_mapper: Final[ErrorMapper[AddTagsErrorBody]] = _AddTagsError()
