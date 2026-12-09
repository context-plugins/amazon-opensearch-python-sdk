from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EsTag(SdkBaseModel):
    key: str = Field(alias="Key")
    """Specifies the TagKey, the name of the tag. Tag keys must be unique for the Elasticsearch domain to which they are
    attached."""

    value: str = Field(alias="Value")
    """Specifies the TagValue, the value assigned to the corresponding tag key. Tag values can be null and do not have
    to be unique in a tag set. For example, you can have a key value pair in a tag set of project : Trinity and
    cost-center : Trinity"""


class EsTagDict(TypedDict):
    key: str
    value: str
