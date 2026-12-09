from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_es_auto_tune_options_output import StateEsAutoTuneOptionsOutputOrStr


class EsAutoTuneOptionsOutput(SdkBaseModel):
    state: Optional[StateEsAutoTuneOptionsOutputOrStr] = Field(default=UNSET, alias="State")
    """Specifies the AutoTuneState for the Elasticsearch domain."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """Specifies the error message while enabling or disabling the Auto-Tune."""


class EsAutoTuneOptionsOutputDict(TypedDict):
    state: NotRequired[StateEsAutoTuneOptionsOutputOrStr]
    error_message: NotRequired[str]
