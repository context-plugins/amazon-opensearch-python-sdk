from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aoss_tag import AossTag, AossTagDict


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[AossTag]] = UNSET
    """The tags associated with the resource."""


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[AossTagDict]]
