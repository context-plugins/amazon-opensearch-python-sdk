from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StreamBucketConfig(SdkBaseModel):
    bucket: str
    """The name or Amazon Resource Name (ARN) of the Amazon S3 bucket to ingest data from."""

    bucket_owner_account_id: Optional[str] = Field(default=UNSET, alias="bucketOwnerAccountId")
    """The AWS account ID that owns the S3 bucket. Optional. If omitted, the control plane derives it from the account
    segment of sqsArn."""

    initial_scan: Optional[str] = Field(default=UNSET, alias="initialScan")
    """Specifies whether to perform a one-time scan of the objects that already exist in the bucket before the stream
    begins processing Amazon S3 event notifications. If DISABLED, only new objects are ingested."""


class StreamBucketConfigDict(TypedDict):
    bucket: str
    bucket_owner_account_id: NotRequired[str]
    initial_scan: NotRequired[str]
