from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .collection_group_detail import CollectionGroupDetail, CollectionGroupDetailDict
from .collection_group_error_detail import CollectionGroupErrorDetail, CollectionGroupErrorDetailDict


class BatchGetCollectionGroupResponse(SdkBaseModel):
    collection_group_details: Optional[list[CollectionGroupDetail]] = Field(
        default=UNSET, alias="collectionGroupDetails"
    )
    """Details about each collection group."""

    collection_group_error_details: Optional[list[CollectionGroupErrorDetail]] = Field(
        default=UNSET, alias="collectionGroupErrorDetails"
    )
    """Error information for the request."""


class BatchGetCollectionGroupResponseDict(TypedDict):
    collection_group_details: NotRequired[list[CollectionGroupDetailDict]]
    collection_group_error_details: NotRequired[list[CollectionGroupErrorDetailDict]]
