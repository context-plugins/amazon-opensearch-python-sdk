from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource to remove tags from. The resource must be active (not in the
    DELETING state), and must be owned by the account ID included in the request."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """The tag or set of tags to remove from the resource. All tag keys in the request must be unique."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
