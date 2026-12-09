from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSecurityConfigErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSecurityConfigError:
    def map(self, status_code: int, content: bytes) -> DeleteSecurityConfigErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_security_config_error_mapper: Final[ErrorMapper[DeleteSecurityConfigErrorBody]] = _DeleteSecurityConfigError()
