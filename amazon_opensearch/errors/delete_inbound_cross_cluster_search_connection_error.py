from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.disabled_operation_exception import DisabledOperationException

DeleteInboundCrossClusterSearchConnectionErrorBody: TypeAlias = DisabledOperationException | RawError


@dataclass(frozen=True, slots=True)
class _DeleteInboundCrossClusterSearchConnectionError:
    def map(self, status_code: int, content: bytes) -> DeleteInboundCrossClusterSearchConnectionErrorBody:
        match status_code:
            case 409:
                return decode_json[DisabledOperationException](content)
            case _:
                return RawError(status_code, content)


delete_inbound_cross_cluster_search_connection_error_mapper: Final[
    ErrorMapper[DeleteInboundCrossClusterSearchConnectionErrorBody]
] = _DeleteInboundCrossClusterSearchConnectionError()
