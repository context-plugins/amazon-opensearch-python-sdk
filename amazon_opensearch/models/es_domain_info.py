from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.engine_type_es_domain_info import EngineTypeEsDomainInfoOrStr


class EsDomainInfo(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """Specifies the DomainName."""

    engine_type: Optional[EngineTypeEsDomainInfoOrStr] = Field(default=UNSET, alias="EngineType")
    """Specifies the EngineType of the domain."""


class EsDomainInfoDict(TypedDict):
    domain_name: NotRequired[str]
    engine_type: NotRequired[EngineTypeEsDomainInfoOrStr]
