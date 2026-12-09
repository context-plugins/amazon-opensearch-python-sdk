from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.conflict_exception import ConflictException
from ..models.internal_exception import InternalException

DissociatePackagesErrorBody: TypeAlias = BaseExceptionModel | ConflictException | InternalException | RawError


@dataclass(frozen=True, slots=True)
class _DissociatePackagesError:
    def map(self, status_code: int, content: bytes) -> DissociatePackagesErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


dissociate_packages_error_mapper: Final[ErrorMapper[DissociatePackagesErrorBody]] = _DissociatePackagesError()
