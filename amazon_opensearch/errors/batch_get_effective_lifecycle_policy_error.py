from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetEffectiveLifecyclePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetEffectiveLifecyclePolicyError:
    def map(self, status_code: int, content: bytes) -> BatchGetEffectiveLifecyclePolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_effective_lifecycle_policy_error_mapper: Final[
    ErrorMapper[BatchGetEffectiveLifecyclePolicyErrorBody]
] = _BatchGetEffectiveLifecyclePolicyError()
