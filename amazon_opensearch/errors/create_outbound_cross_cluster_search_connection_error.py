from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.disabled_operation_exception import DisabledOperationException
from ..models.internal_exception import InternalException

CreateOutboundCrossClusterSearchConnectionErrorBody: TypeAlias = (
    DisabledOperationException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateOutboundCrossClusterSearchConnectionError:
    def map(self, status_code: int, content: bytes) -> CreateOutboundCrossClusterSearchConnectionErrorBody:
        match status_code:
            case 409:
                return decode_json[DisabledOperationException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


create_outbound_cross_cluster_search_connection_error_mapper: Final[
    ErrorMapper[CreateOutboundCrossClusterSearchConnectionErrorBody]
] = _CreateOutboundCrossClusterSearchConnectionError()
