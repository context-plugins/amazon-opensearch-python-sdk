from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.dependency_failure_exception import DependencyFailureException
from ..models.disabled_operation_exception import DisabledOperationException
from ..models.internal_exception import InternalException

DescribeDomainNodesErrorBody: TypeAlias = (
    BaseExceptionModel | DisabledOperationException | DependencyFailureException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeDomainNodesError:
    def map(self, status_code: int, content: bytes) -> DescribeDomainNodesErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 409:
                return decode_json[DisabledOperationException](content)
            case 424:
                return decode_json[DependencyFailureException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


describe_domain_nodes_error_mapper: Final[ErrorMapper[DescribeDomainNodesErrorBody]] = _DescribeDomainNodesError()
