from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.access_policy import AccessPolicy
from .apis.capability import Capability
from .apis.collection import Collection
from .apis.collection_group import CollectionGroup
from .apis.config import Config
from .apis.data_source_api import DataSourceApi
from .apis.domain import Domain
from .apis.es import Es
from .apis.index import Index
from .apis.ingestion_job import IngestionJob
from .apis.ingestion_stream import IngestionStream
from .apis.lifecycle_policy import LifecyclePolicy
from .apis.open_search import OpenSearch
from .apis.operations import Operations
from .apis.osis import Osis
from .apis.packages import Packages
from .apis.replication import Replication
from .apis.security_config import SecurityConfig
from .apis.security_policy import SecurityPolicy
from .apis.tags import Tags
from .apis.tags_removal import TagsRemoval
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonOpensearchClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonOpensearchClient(BaseAmazonOpensearchClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonOpensearchClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_OPENSEARCH_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def access_policy(self) -> AccessPolicy:
        return AccessPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def capability(self) -> Capability:
        return Capability(self._raw_client, self._server, self._auth)

    @cached_property
    def collection(self) -> Collection:
        return Collection(self._raw_client, self._server, self._auth)

    @cached_property
    def collection_group(self) -> CollectionGroup:
        return CollectionGroup(self._raw_client, self._server, self._auth)

    @cached_property
    def config(self) -> Config:
        return Config(self._raw_client, self._server, self._auth)

    @cached_property
    def data_source_api(self) -> DataSourceApi:
        return DataSourceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def domain(self) -> Domain:
        return Domain(self._raw_client, self._server, self._auth)

    @cached_property
    def es(self) -> Es:
        return Es(self._raw_client, self._server, self._auth)

    @cached_property
    def index(self) -> Index:
        return Index(self._raw_client, self._server, self._auth)

    @cached_property
    def ingestion_job(self) -> IngestionJob:
        return IngestionJob(self._raw_client, self._server, self._auth)

    @cached_property
    def ingestion_stream(self) -> IngestionStream:
        return IngestionStream(self._raw_client, self._server, self._auth)

    @cached_property
    def lifecycle_policy(self) -> LifecyclePolicy:
        return LifecyclePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def open_search(self) -> OpenSearch:
        return OpenSearch(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def osis(self) -> Osis:
        return Osis(self._raw_client, self._server, self._auth)

    @cached_property
    def packages(self) -> Packages:
        return Packages(self._raw_client, self._server, self._auth)

    @cached_property
    def replication(self) -> Replication:
        return Replication(self._raw_client, self._server, self._auth)

    @cached_property
    def security_config(self) -> SecurityConfig:
        return SecurityConfig(self._raw_client, self._server, self._auth)

    @cached_property
    def security_policy(self) -> SecurityPolicy:
        return SecurityPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def tags_removal(self) -> TagsRemoval:
        return TagsRemoval(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonOpensearchClient
