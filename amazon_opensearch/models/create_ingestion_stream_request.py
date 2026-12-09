from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aoss_tag import AossTag, AossTagDict
from .ingestion_stream_source import IngestionStreamSource, IngestionStreamSourceDict


class CreateIngestionStreamRequest(SdkBaseModel):
    collection_id: str = Field(alias="collectionId")
    """The unique identifier of the collection to ingest data into."""

    ingestion_stream_name: str = Field(alias="ingestionStreamName")
    """The name of the ingestion stream. The name must be unique within the collection."""

    index_name: str = Field(alias="indexName")
    """The name of the index to ingest documents into."""

    failure_index_name: Optional[str] = Field(default=UNSET, alias="failureIndexName")
    """The name of the index where documents that fail to be ingested are recorded."""

    source: IngestionStreamSource
    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role that OpenSearch Serverless assumes to read data from the source.
    The role must be in the same account as the collection."""

    tags: Optional[list[AossTag]] = UNSET
    """An arbitrary set of tags (key–value pairs) to associate with the ingestion stream."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """Unique, case-sensitive identifier to ensure idempotency of the request."""


class CreateIngestionStreamRequestDict(TypedDict):
    collection_id: str
    ingestion_stream_name: str
    index_name: str
    failure_index_name: NotRequired[str]
    source: IngestionStreamSourceDict
    role_arn: str
    tags: NotRequired[list[AossTagDict]]
    client_token: NotRequired[str]
