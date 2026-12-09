from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.conflict_exception import ConflictException
from ..models.internal_exception import InternalException
from ..models.validation_exception import ValidationException

DeregisterCapabilityErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | ConflictException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeregisterCapabilityError:
    def map(self, status_code: int, content: bytes) -> DeregisterCapabilityErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


deregister_capability_error_mapper: Final[ErrorMapper[DeregisterCapabilityErrorBody]] = _DeregisterCapabilityError()
