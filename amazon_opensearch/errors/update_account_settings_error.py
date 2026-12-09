from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAccountSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAccountSettingsError:
    def map(self, status_code: int, content: bytes) -> UpdateAccountSettingsErrorBody:
        match status_code:
            case 400 | 402 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_account_settings_error_mapper: Final[ErrorMapper[UpdateAccountSettingsErrorBody]] = _UpdateAccountSettingsError()
