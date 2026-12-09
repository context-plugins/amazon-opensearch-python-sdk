from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAccountSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAccountSettingsError:
    def map(self, status_code: int, content: bytes) -> GetAccountSettingsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_account_settings_error_mapper: Final[ErrorMapper[GetAccountSettingsErrorBody]] = _GetAccountSettingsError()
