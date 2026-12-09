from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.access_policy import AsyncAccessPolicy
from .apis.capability import AsyncCapability
from .apis.collection import AsyncCollection
from .apis.collection_group import AsyncCollectionGroup
from .apis.config import AsyncConfig
from .apis.data_source_api import AsyncDataSourceApi
from .apis.domain import AsyncDomain
from .apis.es import AsyncEs
from .apis.index import AsyncIndex
from .apis.ingestion_job import AsyncIngestionJob
from .apis.ingestion_stream import AsyncIngestionStream
from .apis.lifecycle_policy import AsyncLifecyclePolicy
from .apis.open_search import AsyncOpenSearch
from .apis.operations import AsyncOperations
from .apis.osis import AsyncOsis
from .apis.packages import AsyncPackages
from .apis.replication import AsyncReplication
from .apis.security_config import AsyncSecurityConfig
from .apis.security_policy import AsyncSecurityPolicy
from .apis.tags import AsyncTags
from .apis.tags_removal import AsyncTagsRemoval
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonOpensearchClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonOpensearchClient(BaseAmazonOpensearchClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def access_policy(self) -> AsyncAccessPolicy:
        return AsyncAccessPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def capability(self) -> AsyncCapability:
        return AsyncCapability(self._raw_client, self._server, self._auth)

    @cached_property
    def collection(self) -> AsyncCollection:
        return AsyncCollection(self._raw_client, self._server, self._auth)

    @cached_property
    def collection_group(self) -> AsyncCollectionGroup:
        return AsyncCollectionGroup(self._raw_client, self._server, self._auth)

    @cached_property
    def config(self) -> AsyncConfig:
        return AsyncConfig(self._raw_client, self._server, self._auth)

    @cached_property
    def data_source_api(self) -> AsyncDataSourceApi:
        return AsyncDataSourceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def domain(self) -> AsyncDomain:
        return AsyncDomain(self._raw_client, self._server, self._auth)

    @cached_property
    def es(self) -> AsyncEs:
        return AsyncEs(self._raw_client, self._server, self._auth)

    @cached_property
    def index(self) -> AsyncIndex:
        return AsyncIndex(self._raw_client, self._server, self._auth)

    @cached_property
    def ingestion_job(self) -> AsyncIngestionJob:
        return AsyncIngestionJob(self._raw_client, self._server, self._auth)

    @cached_property
    def ingestion_stream(self) -> AsyncIngestionStream:
        return AsyncIngestionStream(self._raw_client, self._server, self._auth)

    @cached_property
    def lifecycle_policy(self) -> AsyncLifecyclePolicy:
        return AsyncLifecyclePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def open_search(self) -> AsyncOpenSearch:
        return AsyncOpenSearch(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def osis(self) -> AsyncOsis:
        return AsyncOsis(self._raw_client, self._server, self._auth)

    @cached_property
    def packages(self) -> AsyncPackages:
        return AsyncPackages(self._raw_client, self._server, self._auth)

    @cached_property
    def replication(self) -> AsyncReplication:
        return AsyncReplication(self._raw_client, self._server, self._auth)

    @cached_property
    def security_config(self) -> AsyncSecurityConfig:
        return AsyncSecurityConfig(self._raw_client, self._server, self._auth)

    @cached_property
    def security_policy(self) -> AsyncSecurityPolicy:
        return AsyncSecurityPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def tags_removal(self) -> AsyncTagsRemoval:
        return AsyncTagsRemoval(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonOpensearchClient
