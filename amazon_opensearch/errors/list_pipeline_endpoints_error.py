from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.osis_access_denied_exception import OsisAccessDeniedException
from ..models.osis_disabled_operation_exception import OsisDisabledOperationException
from ..models.osis_internal_exception import OsisInternalException
from ..models.osis_validation_exception import OsisValidationException

ListPipelineEndpointsErrorBody: TypeAlias = (
    OsisValidationException
    | OsisAccessDeniedException
    | OsisDisabledOperationException
    | OsisInternalException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListPipelineEndpointsError:
    def map(self, status_code: int, content: bytes) -> ListPipelineEndpointsErrorBody:
        match status_code:
            case 400:
                return decode_json[OsisValidationException](content)
            case 403:
                return decode_json[OsisAccessDeniedException](content)
            case 409:
                return decode_json[OsisDisabledOperationException](content)
            case 500:
                return decode_json[OsisInternalException](content)
            case _:
                return RawError(status_code, content)


list_pipeline_endpoints_error_mapper: Final[ErrorMapper[ListPipelineEndpointsErrorBody]] = _ListPipelineEndpointsError()
