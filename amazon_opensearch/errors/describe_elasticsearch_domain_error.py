from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.internal_exception import InternalException
from ..models.resource_not_found_exception import ResourceNotFoundException

DescribeElasticsearchDomainErrorBody: TypeAlias = (
    BaseExceptionModel | ResourceNotFoundException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeElasticsearchDomainError:
    def map(self, status_code: int, content: bytes) -> DescribeElasticsearchDomainErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 409:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


describe_elasticsearch_domain_error_mapper: Final[
    ErrorMapper[DescribeElasticsearchDomainErrorBody]
] = _DescribeElasticsearchDomainError()
