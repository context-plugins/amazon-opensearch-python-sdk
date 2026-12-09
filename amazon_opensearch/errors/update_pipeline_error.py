from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.osis_access_denied_exception import OsisAccessDeniedException
from ..models.osis_conflict_exception import OsisConflictException
from ..models.osis_internal_exception import OsisInternalException
from ..models.osis_resource_not_found_exception import OsisResourceNotFoundException
from ..models.osis_validation_exception import OsisValidationException

UpdatePipelineErrorBody: TypeAlias = (
    OsisValidationException
    | OsisAccessDeniedException
    | OsisResourceNotFoundException
    | OsisConflictException
    | OsisInternalException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdatePipelineError:
    def map(self, status_code: int, content: bytes) -> UpdatePipelineErrorBody:
        match status_code:
            case 400:
                return decode_json[OsisValidationException](content)
            case 403:
                return decode_json[OsisAccessDeniedException](content)
            case 404:
                return decode_json[OsisResourceNotFoundException](content)
            case 409:
                return decode_json[OsisConflictException](content)
            case 500:
                return decode_json[OsisInternalException](content)
            case _:
                return RawError(status_code, content)


update_pipeline_error_mapper: Final[ErrorMapper[UpdatePipelineErrorBody]] = _UpdatePipelineError()
