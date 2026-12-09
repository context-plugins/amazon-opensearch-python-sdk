from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_es_option_status import StateEsOptionStatusOrStr


class EsOptionStatus(SdkBaseModel):
    creation_date: RFC3339DateTime = Field(alias="CreationDate")
    """Timestamp which tells the creation date for the entity."""

    update_date: RFC3339DateTime = Field(alias="UpdateDate")
    """Timestamp which tells the last updated time for the entity."""

    update_version: Optional[int] = Field(default=UNSET, alias="UpdateVersion")
    """Specifies the latest version for the entity."""

    state: StateEsOptionStatusOrStr = Field(alias="State")
    """Provides the OptionState for the Elasticsearch domain."""

    pending_deletion: Optional[bool] = Field(default=UNSET, alias="PendingDeletion")
    """Indicates whether the Elasticsearch domain is being deleted."""


class EsOptionStatusDict(TypedDict):
    creation_date: RFC3339DateTime
    update_date: RFC3339DateTime
    update_version: NotRequired[int]
    state: StateEsOptionStatusOrStr
    pending_deletion: NotRequired[bool]
