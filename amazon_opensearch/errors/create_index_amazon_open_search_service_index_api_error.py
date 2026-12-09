from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateIndexAmazonOpenSearchServiceIndexApiErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateIndexAmazonOpenSearchServiceIndexApiError:
    def map(self, status_code: int, content: bytes) -> CreateIndexAmazonOpenSearchServiceIndexApiErrorBody:
        match status_code:
            case 400 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_index_amazon_open_search_service_index_api_error_mapper: Final[
    ErrorMapper[CreateIndexAmazonOpenSearchServiceIndexApiErrorBody]
] = _CreateIndexAmazonOpenSearchServiceIndexApiError()
