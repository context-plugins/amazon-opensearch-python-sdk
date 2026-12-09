from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.value_type import ValueTypeOrStr


class ModifyingProperties(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the property that is currently being modified."""

    active_value: Optional[str] = Field(default=UNSET, alias="ActiveValue")
    """The current value of the domain property that is being modified."""

    pending_value: Optional[str] = Field(default=UNSET, alias="PendingValue")
    """The value that the property that is currently being modified will eventually have."""

    value_type: Optional[ValueTypeOrStr] = Field(default=UNSET, alias="ValueType")
    """The type of value that is currently being modified. Properties can have two types: PLAIN_TEXT: Contain direct
    values such as "1", "True", or "c5.large.search". STRINGIFIED_JSON: Contain content in JSON format, such as
    {"Enabled":"True"}"."""


class ModifyingPropertiesDict(TypedDict):
    name: NotRequired[str]
    active_value: NotRequired[str]
    pending_value: NotRequired[str]
    value_type: NotRequired[ValueTypeOrStr]
