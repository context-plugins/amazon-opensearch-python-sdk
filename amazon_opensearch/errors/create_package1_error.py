from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.base_exception_model import BaseExceptionModel
from ..models.internal_exception import InternalException
from ..models.invalid_type_exception import InvalidTypeException

CreatePackage1ErrorBody: TypeAlias = (
    BaseExceptionModel | AccessDeniedException | InvalidTypeException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreatePackage1Error:
    def map(self, status_code: int, content: bytes) -> CreatePackage1ErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[InvalidTypeException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


create_package1_error_mapper: Final[ErrorMapper[CreatePackage1ErrorBody]] = _CreatePackage1Error()
