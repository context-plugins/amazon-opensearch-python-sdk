from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lifecycle_policy_identifier import LifecyclePolicyIdentifier, LifecyclePolicyIdentifierDict


class BatchGetLifecyclePolicyRequest(SdkBaseModel):
    identifiers: list[LifecyclePolicyIdentifier]
    """The unique identifiers of policy types and policy names."""


class BatchGetLifecyclePolicyRequestDict(TypedDict):
    identifiers: list[LifecyclePolicyIdentifierDict]
