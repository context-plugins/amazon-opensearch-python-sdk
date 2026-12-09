from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.disabled_operation_exception import DisabledOperationException
from ..models.invalid_pagination_token_exception import InvalidPaginationTokenException

DescribeOutboundConnectionsErrorBody: TypeAlias = (
    InvalidPaginationTokenException | DisabledOperationException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeOutboundConnectionsError:
    def map(self, status_code: int, content: bytes) -> DescribeOutboundConnectionsErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidPaginationTokenException](content)
            case 409:
                return decode_json[DisabledOperationException](content)
            case _:
                return RawError(status_code, content)


describe_outbound_connections_error_mapper: Final[
    ErrorMapper[DescribeOutboundConnectionsErrorBody]
] = _DescribeOutboundConnectionsError()
