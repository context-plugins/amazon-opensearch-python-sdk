from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MigrationSource(SdkBaseModel):
    datasource_arn: str = Field(alias="datasourceArn")
    """The Amazon Resource Name (ARN) of the data source to migrate saved objects from."""


class MigrationSourceDict(TypedDict):
    datasource_arn: str
