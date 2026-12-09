from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.base_exception_model import BaseExceptionModel
from ..models.internal_exception import InternalException
from ..models.resource_not_found_exception import ResourceNotFoundException

ListDomainsForPackage12ErrorBody: TypeAlias = (
    BaseExceptionModel | AccessDeniedException | ResourceNotFoundException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListDomainsForPackage12Error:
    def map(self, status_code: int, content: bytes) -> ListDomainsForPackage12ErrorBody:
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


list_domains_for_package12_error_mapper: Final[
    ErrorMapper[ListDomainsForPackage12ErrorBody]
] = _ListDomainsForPackage12Error()
