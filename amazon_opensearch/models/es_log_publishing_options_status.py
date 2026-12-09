from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .es_log_publishing_option import EsLogPublishingOption, EsLogPublishingOptionDict
from .es_option_status import EsOptionStatus, EsOptionStatusDict


class EsLogPublishingOptionsStatus(SdkBaseModel):
    options: Optional[dict[str, EsLogPublishingOption]] = Field(default=UNSET, alias="Options")
    """The log publishing options configured for the Elasticsearch domain."""

    status: Optional[EsOptionStatus] = Field(default=UNSET, alias="Status")


class EsLogPublishingOptionsStatusDict(TypedDict):
    options: NotRequired[dict[str, EsLogPublishingOptionDict]]
    status: NotRequired[EsOptionStatusDict]
