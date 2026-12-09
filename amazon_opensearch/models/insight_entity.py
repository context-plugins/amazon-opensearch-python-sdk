from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_insight_entity import TypeInsightEntityOrStr


class InsightEntity(SdkBaseModel):
    type_: TypeInsightEntityOrStr = Field(alias="Type")
    """The type of the entity. Possible values are Account and DomainName."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the entity. For DomainName, this is the domain name. For Account, this is the Amazon Web Services
    account ID."""


class InsightEntityDict(TypedDict):
    type_: TypeInsightEntityOrStr
    value: NotRequired[str]
