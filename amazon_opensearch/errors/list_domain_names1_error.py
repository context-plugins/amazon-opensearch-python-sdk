from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel

ListDomainNames1ErrorBody: TypeAlias = BaseExceptionModel | RawError


@dataclass(frozen=True, slots=True)
class _ListDomainNames1Error:
    def map(self, status_code: int, content: bytes) -> ListDomainNames1ErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case _:
                return RawError(status_code, content)


list_domain_names1_error_mapper: Final[ErrorMapper[ListDomainNames1ErrorBody]] = _ListDomainNames1Error()
