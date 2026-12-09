from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .aoss_tag import AossTag, AossTagDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource. The resource must be active (not in the DELETING state), and must
    be owned by the account ID included in the request."""

    tags: list[AossTag]
    """A list of tags (key-value pairs) to add to the resource. All tag keys in the request must be unique."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[AossTagDict]
