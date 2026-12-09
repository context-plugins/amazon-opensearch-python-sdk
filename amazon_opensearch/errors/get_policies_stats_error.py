from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPoliciesStatsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPoliciesStatsError:
    def map(self, status_code: int, content: bytes) -> GetPoliciesStatsErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_policies_stats_error_mapper: Final[ErrorMapper[GetPoliciesStatsErrorBody]] = _GetPoliciesStatsError()
