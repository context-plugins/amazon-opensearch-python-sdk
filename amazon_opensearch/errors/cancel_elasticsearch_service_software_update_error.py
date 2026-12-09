from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.base_exception_model import BaseExceptionModel
from ..models.internal_exception import InternalException
from ..models.resource_not_found_exception import ResourceNotFoundException

CancelElasticsearchServiceSoftwareUpdateErrorBody: TypeAlias = (
    BaseExceptionModel | ResourceNotFoundException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _CancelElasticsearchServiceSoftwareUpdateError:
    def map(self, status_code: int, content: bytes) -> CancelElasticsearchServiceSoftwareUpdateErrorBody:
        match status_code:
            case 400:
                return decode_json[BaseExceptionModel](content)
            case 409:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


cancel_elasticsearch_service_software_update_error_mapper: Final[
    ErrorMapper[CancelElasticsearchServiceSoftwareUpdateErrorBody]
] = _CancelElasticsearchServiceSoftwareUpdateError()
