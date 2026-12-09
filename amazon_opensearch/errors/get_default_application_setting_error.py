from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.internal_exception import InternalException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.validation_exception import ValidationException

GetDefaultApplicationSettingErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | ResourceNotFoundException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetDefaultApplicationSettingError:
    def map(self, status_code: int, content: bytes) -> GetDefaultApplicationSettingErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


get_default_application_setting_error_mapper: Final[
    ErrorMapper[GetDefaultApplicationSettingErrorBody]
] = _GetDefaultApplicationSettingError()
