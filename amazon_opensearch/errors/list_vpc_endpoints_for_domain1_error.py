from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.disabled_operation_exception import DisabledOperationException
from ..models.internal_exception import InternalException

ListVpcEndpointsForDomain1ErrorBody: TypeAlias = (
    BaseExceptionModel | DisabledOperationException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListVpcEndpointsForDomain1Error:
    def map(self, status_code: int, content: bytes) -> ListVpcEndpointsForDomain1ErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 409:
                return decode_json[DisabledOperationException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


list_vpc_endpoints_for_domain1_error_mapper: Final[
    ErrorMapper[ListVpcEndpointsForDomain1ErrorBody]
] = _ListVpcEndpointsForDomain1Error()
