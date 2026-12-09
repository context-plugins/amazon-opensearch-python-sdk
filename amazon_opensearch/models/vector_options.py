from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VectorOptions(SdkBaseModel):
    serverless_vector_acceleration: str = Field(alias="ServerlessVectorAcceleration")
    """Specifies whether serverless vector acceleration is enabled for the collection."""


class VectorOptionsDict(TypedDict):
    serverless_vector_acceleration: str
