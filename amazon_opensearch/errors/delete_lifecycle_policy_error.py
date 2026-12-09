from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLifecyclePolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLifecyclePolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteLifecyclePolicyErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_lifecycle_policy_error_mapper: Final[ErrorMapper[DeleteLifecyclePolicyErrorBody]] = _DeleteLifecyclePolicyError()
