from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityConfigStats(SdkBaseModel):
    saml_config_count: Optional[int] = Field(default=UNSET, alias="SamlConfigCount")
    """The number of security configurations in the current account."""


class SecurityConfigStatsDict(TypedDict):
    saml_config_count: NotRequired[int]
