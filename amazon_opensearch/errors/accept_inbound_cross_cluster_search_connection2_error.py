from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.disabled_operation_exception import DisabledOperationException

AcceptInboundCrossClusterSearchConnection2ErrorBody: TypeAlias = DisabledOperationException | RawError


@dataclass(frozen=True, slots=True)
class _AcceptInboundCrossClusterSearchConnection2Error:
    def map(self, status_code: int, content: bytes) -> AcceptInboundCrossClusterSearchConnection2ErrorBody:
        match status_code:
            case 409:
                return decode_json[DisabledOperationException](content)
            case _:
                return RawError(status_code, content)


accept_inbound_cross_cluster_search_connection2_error_mapper: Final[
    ErrorMapper[AcceptInboundCrossClusterSearchConnection2ErrorBody]
] = _AcceptInboundCrossClusterSearchConnection2Error()
