from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.disabled_operation_exception import DisabledOperationException
from ..models.internal_exception import InternalException
from ..models.validation_exception import ValidationException

DescribeDataSourceAttachmentErrorBody: TypeAlias = (
    ValidationException | AccessDeniedException | DisabledOperationException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeDataSourceAttachmentError:
    def map(self, status_code: int, content: bytes) -> DescribeDataSourceAttachmentErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 409:
                return decode_json[DisabledOperationException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


describe_data_source_attachment_error_mapper: Final[
    ErrorMapper[DescribeDataSourceAttachmentErrorBody]
] = _DescribeDataSourceAttachmentError()
