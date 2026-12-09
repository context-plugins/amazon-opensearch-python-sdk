from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.dependency_failure_exception import DependencyFailureException
from ..models.disabled_operation_exception import DisabledOperationException
from ..models.internal_exception import InternalException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

CreateIndexErrorBody: TypeAlias = (
    ValidationException
    | AccessDeniedException
    | DisabledOperationException
    | DependencyFailureException
    | ThrottlingException
    | InternalException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateIndexError:
    def map(self, status_code: int, content: bytes) -> CreateIndexErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[DisabledOperationException](content)
            case 424:
                return decode_json[DependencyFailureException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


create_index_error_mapper: Final[ErrorMapper[CreateIndexErrorBody]] = _CreateIndexError()
