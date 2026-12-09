from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.disabled_operation_exception import DisabledOperationException

RejectInboundCrossClusterSearchConnectionErrorBody: TypeAlias = DisabledOperationException | RawError


@dataclass(frozen=True, slots=True)
class _RejectInboundCrossClusterSearchConnectionError:
    def map(self, status_code: int, content: bytes) -> RejectInboundCrossClusterSearchConnectionErrorBody:
        match status_code:
            case 409:
                return decode_json[DisabledOperationException](content)
            case _:
                return RawError(status_code, content)


reject_inbound_cross_cluster_search_connection_error_mapper: Final[
    ErrorMapper[RejectInboundCrossClusterSearchConnectionErrorBody]
] = _RejectInboundCrossClusterSearchConnectionError()
