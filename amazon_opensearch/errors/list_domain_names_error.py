from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel

ListDomainNamesErrorBody: TypeAlias = BaseExceptionModel | RawError


@dataclass(frozen=True, slots=True)
class _ListDomainNamesError:
    def map(self, status_code: int, content: bytes) -> ListDomainNamesErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case _:
                return RawError(status_code, content)


list_domain_names_error_mapper: Final[ErrorMapper[ListDomainNamesErrorBody]] = _ListDomainNamesError()
