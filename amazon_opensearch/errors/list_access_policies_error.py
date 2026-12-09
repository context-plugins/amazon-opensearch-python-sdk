from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAccessPoliciesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAccessPoliciesError:
    def map(self, status_code: int, content: bytes) -> ListAccessPoliciesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_access_policies_error_mapper: Final[ErrorMapper[ListAccessPoliciesErrorBody]] = _ListAccessPoliciesError()
