from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_collection_group_detail import UpdateCollectionGroupDetail, UpdateCollectionGroupDetailDict


class UpdateCollectionGroupResponse(SdkBaseModel):
    update_collection_group_detail: Optional[UpdateCollectionGroupDetail] = Field(
        default=UNSET, alias="updateCollectionGroupDetail"
    )


class UpdateCollectionGroupResponseDict(TypedDict):
    update_collection_group_detail: NotRequired[UpdateCollectionGroupDetailDict]
