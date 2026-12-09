from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .saved_object_identifier import SavedObjectIdentifier, SavedObjectIdentifierDict


class ExportOptions(SdkBaseModel):
    types: Optional[list[str]] = UNSET
    """A list of saved object types to include in the migration. Valid values include dashboard, visualization,
    index-pattern, search, and query."""

    objects: Optional[list[SavedObjectIdentifier]] = UNSET
    """A list of specific saved objects to include in the migration, identified by type and ID."""

    include_references_deep: Optional[bool] = Field(default=UNSET, alias="includeReferencesDeep")
    """Specifies whether to include all objects referenced by the exported objects, recursively."""


class ExportOptionsDict(TypedDict):
    types: NotRequired[list[str]]
    objects: NotRequired[list[SavedObjectIdentifierDict]]
    include_references_deep: NotRequired[bool]
