from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.osis_access_denied_exception import OsisAccessDeniedException
from ..models.osis_disabled_operation_exception import OsisDisabledOperationException
from ..models.osis_internal_exception import OsisInternalException
from ..models.osis_resource_not_found_exception import OsisResourceNotFoundException
from ..models.osis_validation_exception import OsisValidationException

UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody: TypeAlias = (
    OsisValidationException
    | OsisAccessDeniedException
    | OsisResourceNotFoundException
    | OsisDisabledOperationException
    | OsisInternalException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _UntagResourceAmazonOpenSearchServiceOperationsApiError:
    def map(self, status_code: int, content: bytes) -> UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody:
        match status_code:
            case 400:
                return decode_json[OsisValidationException](content)
            case 403:
                return decode_json[OsisAccessDeniedException](content)
            case 404:
                return decode_json[OsisResourceNotFoundException](content)
            case 409:
                return decode_json[OsisDisabledOperationException](content)
            case 500:
                return decode_json[OsisInternalException](content)
            case _:
                return RawError(status_code, content)


untag_resource_amazon_open_search_service_operations_api_error_mapper: Final[
    ErrorMapper[UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody]
] = _UntagResourceAmazonOpenSearchServiceOperationsApiError()
