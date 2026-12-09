from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSecurityPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSecurityPolicyError:
    def map(self, status_code: int, content: bytes) -> GetSecurityPolicyErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_security_policy_error_mapper: Final[ErrorMapper[GetSecurityPolicyErrorBody]] = _GetSecurityPolicyError()
