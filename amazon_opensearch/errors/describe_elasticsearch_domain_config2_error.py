from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.internal_exception import InternalException
from ..models.resource_not_found_exception import ResourceNotFoundException

DescribeElasticsearchDomainConfig2ErrorBody: TypeAlias = (
    BaseExceptionModel | ResourceNotFoundException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeElasticsearchDomainConfig2Error:
    def map(self, status_code: int, content: bytes) -> DescribeElasticsearchDomainConfig2ErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 409:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


describe_elasticsearch_domain_config2_error_mapper: Final[
    ErrorMapper[DescribeElasticsearchDomainConfig2ErrorBody]
] = _DescribeElasticsearchDomainConfig2Error()
