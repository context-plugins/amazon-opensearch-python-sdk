from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetVpcEndpointErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetVpcEndpointError:
    def map(self, status_code: int, content: bytes) -> BatchGetVpcEndpointErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_vpc_endpoint_error_mapper: Final[ErrorMapper[BatchGetVpcEndpointErrorBody]] = _BatchGetVpcEndpointError()
