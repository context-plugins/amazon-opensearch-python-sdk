from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_collection_detail import CreateCollectionDetail, CreateCollectionDetailDict


class CreateCollectionResponse(SdkBaseModel):
    create_collection_detail: Optional[CreateCollectionDetail] = Field(default=UNSET, alias="createCollectionDetail")


class CreateCollectionResponseDict(TypedDict):
    create_collection_detail: NotRequired[CreateCollectionDetailDict]
