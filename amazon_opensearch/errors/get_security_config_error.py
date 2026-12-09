from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSecurityConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSecurityConfigError:
    def map(self, status_code: int, content: bytes) -> GetSecurityConfigErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_security_config_error_mapper: Final[ErrorMapper[GetSecurityConfigErrorBody]] = _GetSecurityConfigError()
