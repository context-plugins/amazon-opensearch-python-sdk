from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OpensearchDomainIndex202111RequestUpdateIndex(SdkBaseModel):
    index_schema: dict[str, Any] = Field(alias="IndexSchema")
    """The updated JSON schema for the index including any changes to mappings, settings, and semantic enrichment
    configuration."""


class OpensearchDomainIndex202111RequestUpdateIndexDict(TypedDict):
    index_schema: dict[str, Any]
