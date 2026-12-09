from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLifecyclePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLifecyclePolicyError:
    def map(self, status_code: int, content: bytes) -> UpdateLifecyclePolicyErrorBody:
        match status_code:
            case 400 | 402 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_lifecycle_policy_error_mapper: Final[ErrorMapper[UpdateLifecyclePolicyErrorBody]] = _UpdateLifecyclePolicyError()
