from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateSecurityPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateSecurityPolicyError:
    def map(self, status_code: int, content: bytes) -> CreateSecurityPolicyErrorBody:
        match status_code:
            case 400 | 402 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_security_policy_error_mapper: Final[ErrorMapper[CreateSecurityPolicyErrorBody]] = _CreateSecurityPolicyError()
