from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.internal_exception import InternalException
from ..models.invalid_type_exception import InvalidTypeException

UpdateDomainConfigErrorBody: TypeAlias = BaseExceptionModel | InvalidTypeException | InternalException | RawError


@dataclass(frozen=True, slots=True)
class _UpdateDomainConfigError:
    def map(self, status_code: int, content: bytes) -> UpdateDomainConfigErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 409:
                return decode_json[InvalidTypeException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


update_domain_config_error_mapper: Final[ErrorMapper[UpdateDomainConfigErrorBody]] = _UpdateDomainConfigError()
