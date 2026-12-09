from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InsightFeedbackEntity(SdkBaseModel):
    type_: Literal["DomainName"] = Field(default="DomainName", alias="Type")
    """The type of the entity. Possible values are DomainName."""

    value: str = Field(alias="Value")
    """The value of the entity, such as a domain name."""


class InsightFeedbackEntityDict(TypedDict):
    type_: Literal["DomainName"]
    value: str
