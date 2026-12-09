from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lifecycle_policy_resource_identifier import (
    LifecyclePolicyResourceIdentifier,
    LifecyclePolicyResourceIdentifierDict,
)


class BatchGetEffectiveLifecyclePolicyRequest(SdkBaseModel):
    resource_identifiers: list[LifecyclePolicyResourceIdentifier] = Field(alias="resourceIdentifiers")
    """The unique identifiers of policy types and resource names."""


class BatchGetEffectiveLifecyclePolicyRequestDict(TypedDict):
    resource_identifiers: list[LifecyclePolicyResourceIdentifierDict]
