from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.base_exception_model import BaseExceptionModel
from ..models.disabled_operation_exception import DisabledOperationException
from ..models.internal_exception import InternalException

GetApplicationErrorBody: TypeAlias = (
    BaseExceptionModel | AccessDeniedException | DisabledOperationException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetApplicationError:
    def map(self, status_code: int, content: bytes) -> GetApplicationErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[DisabledOperationException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


get_application_error_mapper: Final[ErrorMapper[GetApplicationErrorBody]] = _GetApplicationError()
