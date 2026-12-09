from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_collection_detail import DeleteCollectionDetail, DeleteCollectionDetailDict


class DeleteCollectionResponse(SdkBaseModel):
    delete_collection_detail: Optional[DeleteCollectionDetail] = Field(default=UNSET, alias="deleteCollectionDetail")


class DeleteCollectionResponseDict(TypedDict):
    delete_collection_detail: NotRequired[DeleteCollectionDetailDict]
