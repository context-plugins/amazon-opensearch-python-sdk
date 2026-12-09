from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.base_exception_model import BaseExceptionModel
from ..models.conflict_exception import ConflictException
from ..models.internal_exception import InternalException

AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody: TypeAlias = (
    BaseExceptionModel | AccessDeniedException | ConflictException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _AssociatePackageAmazonOpenSearchServicePackagesApiError:
    def map(self, status_code: int, content: bytes) -> AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


associate_package_amazon_open_search_service_packages_api_error_mapper: Final[
    ErrorMapper[AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody]
] = _AssociatePackageAmazonOpenSearchServicePackagesApiError()
