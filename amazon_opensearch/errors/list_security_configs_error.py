from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSecurityConfigsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSecurityConfigsError:
    def map(self, status_code: int, content: bytes) -> ListSecurityConfigsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_security_configs_error_mapper: Final[ErrorMapper[ListSecurityConfigsErrorBody]] = _ListSecurityConfigsError()
