from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSecurityPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSecurityPolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteSecurityPolicyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_security_policy_error_mapper: Final[ErrorMapper[DeleteSecurityPolicyErrorBody]] = _DeleteSecurityPolicyError()
