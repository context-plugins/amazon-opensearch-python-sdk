from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IngestionJobS3Source(SdkBaseModel):
    bucket: Optional[str] = UNSET
    """The name or Amazon Resource Name (ARN) of the Amazon S3 bucket to ingest data from."""

    bucket_owner_account_id: Optional[str] = Field(default=UNSET, alias="bucketOwnerAccountId")
    """The Amazon Web Services account ID that owns the Amazon S3 bucket."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """A key prefix that limits ingestion to objects in the Amazon S3 bucket whose keys begin with the prefix."""


class IngestionJobS3SourceDict(TypedDict):
    bucket: NotRequired[str]
    bucket_owner_account_id: NotRequired[str]
    key_prefix: NotRequired[str]
