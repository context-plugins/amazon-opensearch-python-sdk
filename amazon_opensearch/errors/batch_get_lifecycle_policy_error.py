from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetLifecyclePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetLifecyclePolicyError:
    def map(self, status_code: int, content: bytes) -> BatchGetLifecyclePolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_lifecycle_policy_error_mapper: Final[
    ErrorMapper[BatchGetLifecyclePolicyErrorBody]
] = _BatchGetLifecyclePolicyError()
