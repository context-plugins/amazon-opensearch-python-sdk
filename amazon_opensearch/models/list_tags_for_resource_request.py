from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource. The resource must be active (not in the DELETING state), and must
    be owned by the account ID included in the request."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
