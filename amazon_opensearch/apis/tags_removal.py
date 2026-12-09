from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.remove_tags1_error import RemoveTags1ErrorBody, remove_tags1_error_mapper
from ..errors.remove_tags_error import RemoveTagsErrorBody, remove_tags_error_mapper
from ..models.tags_removal201511_request import TagsRemoval201511Request, TagsRemoval201511RequestDict
from ..models.tags_removal202111_request import TagsRemoval202111Request, TagsRemoval202111RequestDict
from ..server.server import Server


class TagsRemoval:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsRemovalWithRawResponse(client, server, auth)

    def remove_tags(
        self,
        *,
        body: TagsRemoval202111Request | TagsRemoval202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Removes the specified set of tags from an Amazon OpenSearch Service domain, data source, or application. For
        more information, see Tagging Amazon OpenSearch Service resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ``error`` is ``BaseExceptionModel |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.remove_tags(body=body, request_options=request_options))

    def remove_tags1(
        self,
        *,
        body: TagsRemoval201511Request | TagsRemoval201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Removes the specified set of tags from the specified Elasticsearch domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ``error`` is ``BaseExceptionModel |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.remove_tags1(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsRemovalWithRawResponse:
        return self._with_raw_response


class AsyncTagsRemoval:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsRemovalWithRawResponse(client, server, auth)

    async def remove_tags(
        self,
        *,
        body: TagsRemoval202111Request | TagsRemoval202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Removes the specified set of tags from an Amazon OpenSearch Service domain, data source, or application. For
        more information, see Tagging Amazon OpenSearch Service resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ``error`` is ``BaseExceptionModel |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.remove_tags(body=body, request_options=request_options))

    async def remove_tags1(
        self,
        *,
        body: TagsRemoval201511Request | TagsRemoval201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Removes the specified set of tags from the specified Elasticsearch domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ``error`` is ``BaseExceptionModel |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.remove_tags1(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTagsRemovalWithRawResponse:
        return self._with_raw_response


class TagsRemovalWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def remove_tags(
        self,
        *,
        body: TagsRemoval202111Request | TagsRemoval202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RemoveTagsErrorBody]:
        """Removes the specified set of tags from an Amazon OpenSearch Service domain, data source, or application. For
        more information, see Tagging Amazon OpenSearch Service resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/tags-removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRemoval202111Request | TagsRemoval202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=remove_tags_error_mapper,
            request_options=request_options,
        )

    def remove_tags1(
        self,
        *,
        body: TagsRemoval201511Request | TagsRemoval201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RemoveTags1ErrorBody]:
        """Removes the specified set of tags from the specified Elasticsearch domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/tags-removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRemoval201511Request | TagsRemoval201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=remove_tags1_error_mapper,
            request_options=request_options,
        )


class AsyncTagsRemovalWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def remove_tags(
        self,
        *,
        body: TagsRemoval202111Request | TagsRemoval202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RemoveTagsErrorBody]:
        """Removes the specified set of tags from an Amazon OpenSearch Service domain, data source, or application. For
        more information, see Tagging Amazon OpenSearch Service resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/tags-removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRemoval202111Request | TagsRemoval202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=remove_tags_error_mapper,
            request_options=request_options,
        )

    async def remove_tags1(
        self,
        *,
        body: TagsRemoval201511Request | TagsRemoval201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RemoveTags1ErrorBody]:
        """Removes the specified set of tags from the specified Elasticsearch domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/tags-removal"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRemoval201511Request | TagsRemoval201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=remove_tags1_error_mapper,
            request_options=request_options,
        )
