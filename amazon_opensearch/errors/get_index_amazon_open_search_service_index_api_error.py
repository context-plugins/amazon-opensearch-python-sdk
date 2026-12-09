from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetIndexAmazonOpenSearchServiceIndexApiErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetIndexAmazonOpenSearchServiceIndexApiError:
    def map(self, status_code: int, content: bytes) -> GetIndexAmazonOpenSearchServiceIndexApiErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_index_amazon_open_search_service_index_api_error_mapper: Final[
    ErrorMapper[GetIndexAmazonOpenSearchServiceIndexApiErrorBody]
] = _GetIndexAmazonOpenSearchServiceIndexApiError()
