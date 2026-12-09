from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.conflict_exception import ConflictException
from ..models.internal_exception import InternalException

CreateVpcEndpoint2ErrorBody: TypeAlias = BaseExceptionModel | ConflictException | InternalException | RawError


@dataclass(frozen=True, slots=True)
class _CreateVpcEndpoint2Error:
    def map(self, status_code: int, content: bytes) -> CreateVpcEndpoint2ErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 409:
                return decode_json[ConflictException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


create_vpc_endpoint2_error_mapper: Final[ErrorMapper[CreateVpcEndpoint2ErrorBody]] = _CreateVpcEndpoint2Error()
