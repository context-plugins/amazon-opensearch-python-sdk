from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLifecyclePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLifecyclePolicyError:
    def map(self, status_code: int, content: bytes) -> CreateLifecyclePolicyErrorBody:
        match status_code:
            case 400 | 402 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_lifecycle_policy_error_mapper: Final[ErrorMapper[CreateLifecyclePolicyErrorBody]] = _CreateLifecyclePolicyError()
