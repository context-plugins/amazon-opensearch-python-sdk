from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteIndexAmazonOpenSearchServiceIndexApiError:
    def map(self, status_code: int, content: bytes) -> DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_index_amazon_open_search_service_index_api_error_mapper: Final[
    ErrorMapper[DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody]
] = _DeleteIndexAmazonOpenSearchServiceIndexApiError()
