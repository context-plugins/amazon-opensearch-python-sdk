from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.disabled_operation_exception import DisabledOperationException

DeleteInboundConnectionErrorBody: TypeAlias = DisabledOperationException | RawError


@dataclass(frozen=True, slots=True)
class _DeleteInboundConnectionError:
    def map(self, status_code: int, content: bytes) -> DeleteInboundConnectionErrorBody:
        match status_code:
            case 409:
                return decode_json[DisabledOperationException](content)
            case _:
                return RawError(status_code, content)


delete_inbound_connection_error_mapper: Final[
    ErrorMapper[DeleteInboundConnectionErrorBody]
] = _DeleteInboundConnectionError()
