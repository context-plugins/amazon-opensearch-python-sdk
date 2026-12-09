from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateSecurityConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateSecurityConfigError:
    def map(self, status_code: int, content: bytes) -> UpdateSecurityConfigErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_security_config_error_mapper: Final[ErrorMapper[UpdateSecurityConfigErrorBody]] = _UpdateSecurityConfigError()
