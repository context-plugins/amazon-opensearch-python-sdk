from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_bucket_config import StreamBucketConfig, StreamBucketConfigDict


class IngestionStreamS3Source(SdkBaseModel):
    sqs_arn: str = Field(alias="sqsArn")
    """The Amazon Resource Name (ARN) of the Amazon SQS queue that receives Amazon S3 event notifications for the source
    buckets."""

    buckets: Optional[list[StreamBucketConfig]] = UNSET
    """The configuration for each Amazon S3 bucket that the ingestion stream ingests data from."""


class IngestionStreamS3SourceDict(TypedDict):
    sqs_arn: str
    buckets: NotRequired[list[StreamBucketConfigDict]]
