from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.base_exception_model import BaseExceptionModel
from ..models.internal_exception import InternalException
from ..models.resource_not_found_exception import ResourceNotFoundException

ListPackagesForDomain12ErrorBody: TypeAlias = (
    BaseExceptionModel | AccessDeniedException | ResourceNotFoundException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListPackagesForDomain12Error:
    def map(self, status_code: int, content: bytes) -> ListPackagesForDomain12ErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


list_packages_for_domain12_error_mapper: Final[
    ErrorMapper[ListPackagesForDomain12ErrorBody]
] = _ListPackagesForDomain12Error()
