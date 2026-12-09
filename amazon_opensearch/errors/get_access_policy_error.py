from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAccessPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAccessPolicyError:
    def map(self, status_code: int, content: bytes) -> GetAccessPolicyErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_access_policy_error_mapper: Final[ErrorMapper[GetAccessPolicyErrorBody]] = _GetAccessPolicyError()
