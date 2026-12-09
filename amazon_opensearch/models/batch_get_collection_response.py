from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collection_detail import CollectionDetail, CollectionDetailDict
from .collection_error_detail import CollectionErrorDetail, CollectionErrorDetailDict


class BatchGetCollectionResponse(SdkBaseModel):
    collection_details: Optional[list[CollectionDetail]] = Field(default=UNSET, alias="collectionDetails")
    """Details about each collection."""

    collection_error_details: Optional[list[CollectionErrorDetail]] = Field(
        default=UNSET, alias="collectionErrorDetails"
    )
    """Error information for the request."""


class BatchGetCollectionResponseDict(TypedDict):
    collection_details: NotRequired[list[CollectionDetailDict]]
    collection_error_details: NotRequired[list[CollectionErrorDetailDict]]
