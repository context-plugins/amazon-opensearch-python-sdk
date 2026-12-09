from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_collection_group_detail import CreateCollectionGroupDetail, CreateCollectionGroupDetailDict


class CreateCollectionGroupResponse(SdkBaseModel):
    create_collection_group_detail: Optional[CreateCollectionGroupDetail] = Field(
        default=UNSET, alias="createCollectionGroupDetail"
    )


class CreateCollectionGroupResponseDict(TypedDict):
    create_collection_group_detail: NotRequired[CreateCollectionGroupDetailDict]
