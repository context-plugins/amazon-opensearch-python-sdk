from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_glue_data_catalog import S3GlueDataCatalog, S3GlueDataCatalogDict


class DataSourceType(SdkBaseModel):
    """Exactly one member is set."""

    s3_glue_data_catalog: Optional[S3GlueDataCatalog] = Field(default=UNSET, alias="S3GlueDataCatalog")


class DataSourceTypeDict(TypedDict):
    s3_glue_data_catalog: NotRequired[S3GlueDataCatalogDict]
