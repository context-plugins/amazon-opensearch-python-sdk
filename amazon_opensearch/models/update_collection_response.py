from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_collection_detail import UpdateCollectionDetail, UpdateCollectionDetailDict


class UpdateCollectionResponse(SdkBaseModel):
    update_collection_detail: Optional[UpdateCollectionDetail] = Field(default=UNSET, alias="updateCollectionDetail")


class UpdateCollectionResponseDict(TypedDict):
    update_collection_detail: NotRequired[UpdateCollectionDetailDict]
