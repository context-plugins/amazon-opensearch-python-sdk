from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.engine_type import EngineTypeOrStr


class DomainInfo(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """Name of the domain."""

    engine_type: Optional[EngineTypeOrStr] = Field(default=UNSET, alias="EngineType")
    """The type of search engine that the domain is running.OpenSearch for an OpenSearch engine, or Elasticsearch for a
    legacy Elasticsearch OSS engine."""


class DomainInfoDict(TypedDict):
    domain_name: NotRequired[str]
    engine_type: NotRequired[EngineTypeOrStr]
