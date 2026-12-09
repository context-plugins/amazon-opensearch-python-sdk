from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SavedObjectIdentifier(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of the saved object, such as dashboard, visualization, index-pattern, search, or query."""

    id: str
    """The unique identifier of the saved object."""


class SavedObjectIdentifierDict(TypedDict):
    type_: str
    id: str
