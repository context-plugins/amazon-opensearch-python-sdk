from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PackageSource(SdkBaseModel):
    s3_bucket_name: Optional[str] = Field(default=UNSET, alias="S3BucketName")
    """The name of the Amazon S3 bucket containing the package."""

    s3_key: Optional[str] = Field(default=UNSET, alias="S3Key")
    """Key (file name) of the package."""


class PackageSourceDict(TypedDict):
    s3_bucket_name: NotRequired[str]
    s3_key: NotRequired[str]
