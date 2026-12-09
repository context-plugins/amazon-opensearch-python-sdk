from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LifecyclePolicyResourceIdentifier(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of lifecycle policy."""

    resource: str
    """The name of the OpenSearch Serverless ilndex resource."""


class LifecyclePolicyResourceIdentifierDict(TypedDict):
    type_: str
    resource: str
