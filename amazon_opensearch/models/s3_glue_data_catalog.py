from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3GlueDataCatalog(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """>The Amazon Resource Name (ARN) for the S3 Glue Data Catalog."""


class S3GlueDataCatalogDict(TypedDict):
    role_arn: NotRequired[str]
