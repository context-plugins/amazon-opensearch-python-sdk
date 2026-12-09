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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.add_tags1_error import AddTags1ErrorBody, add_tags1_error_mapper
from ..errors.add_tags_error import AddTagsErrorBody, add_tags_error_mapper
from ..errors.list_tags1_error import ListTags1ErrorBody, list_tags1_error_mapper
from ..errors.list_tags_error import ListTagsErrorBody, list_tags_error_mapper
from ..errors.list_tags_for_resource2_error import ListTagsForResource2ErrorBody, list_tags_for_resource2_error_mapper
from ..models.enums.x_amz_target_amazon_open_search_service_tags_api import (
    XAmzTargetAmazonOpenSearchServiceTagsApiOrStr,
)
from ..models.es_list_tags_response import EsListTagsResponse
from ..models.list_tags_response import ListTagsResponse
from ..models.tags201511_request import Tags201511Request, Tags201511RequestDict
from ..models.tags202111_request import Tags202111Request, Tags202111RequestDict
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def add_tags(
        self,
        *,
        body: Tags202111Request | Tags202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Attaches tags to an existing Amazon OpenSearch Service domain, data source, or application. Tags are a set of
        case-sensitive key-value pairs. A domain, data source, or application can have up to 10 tags. For more
        information, see Tagging Amazon OpenSearch Service resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException LimitExceededException ``error`` is
                ``BaseExceptionModel | LimitExceededException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.add_tags(body=body, request_options=request_options))

    def add_tags1(
        self,
        *,
        body: Tags201511Request | Tags201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Attaches tags to an existing Elasticsearch domain. Tags are a set of case-sensitive key value pairs. An
        Elasticsearch domain may have up to 10 tags. See Tagging Amazon Elasticsearch Service Domains for more
        information.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException LimitExceededException ``error`` is
                ``BaseExceptionModel | LimitExceededException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.add_tags1(body=body, request_options=request_options))

    def list_tags(self, arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsResponse:
        """Returns all resource tags for an Amazon OpenSearch Service domain, data source, or application. For more
        information, see Tagging Amazon OpenSearch Service resources.

        Args:
            arn: Amazon Resource Name (ARN) for the domain, data source, or application to view tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.list_tags(arn, request_options=request_options))

    def list_tags1(self, arn: str, *, request_options: RequestOptionsOrDict | None = None) -> EsListTagsResponse:
        """Returns all tags for the given Elasticsearch domain.

        Args:
            arn: Specify the ARN for the Elasticsearch domain to which the tags are attached that you want to view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.list_tags1(arn, request_options=request_options))

    def list_tags_for_resource2(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceTagsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the tags for an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def add_tags(
        self,
        *,
        body: Tags202111Request | Tags202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Attaches tags to an existing Amazon OpenSearch Service domain, data source, or application. Tags are a set of
        case-sensitive key-value pairs. A domain, data source, or application can have up to 10 tags. For more
        information, see Tagging Amazon OpenSearch Service resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException LimitExceededException ``error`` is
                ``BaseExceptionModel | LimitExceededException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.add_tags(body=body, request_options=request_options))

    async def add_tags1(
        self,
        *,
        body: Tags201511Request | Tags201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Attaches tags to an existing Elasticsearch domain. Tags are a set of case-sensitive key value pairs. An
        Elasticsearch domain may have up to 10 tags. See Tagging Amazon Elasticsearch Service Domains for more
        information.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException LimitExceededException ``error`` is
                ``BaseExceptionModel | LimitExceededException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.add_tags1(body=body, request_options=request_options))

    async def list_tags(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListTagsResponse:
        """Returns all resource tags for an Amazon OpenSearch Service domain, data source, or application. For more
        information, see Tagging Amazon OpenSearch Service resources.

        Args:
            arn: Amazon Resource Name (ARN) for the domain, data source, or application to view tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.list_tags(arn, request_options=request_options))

    async def list_tags1(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EsListTagsResponse:
        """Returns all tags for the given Elasticsearch domain.

        Args:
            arn: Specify the ARN for the Elasticsearch domain to which the tags are attached that you want to view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.list_tags1(arn, request_options=request_options))

    async def list_tags_for_resource2(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceTagsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the tags for an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource2(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags(
        self,
        *,
        body: Tags202111Request | Tags202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AddTagsErrorBody]:
        """Attaches tags to an existing Amazon OpenSearch Service domain, data source, or application. Tags are a set of
        case-sensitive key-value pairs. A domain, data source, or application can have up to 10 tags. For more
        information, see Tagging Amazon OpenSearch Service resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Tags202111Request | Tags202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=add_tags_error_mapper,
            request_options=request_options,
        )

    def add_tags1(
        self,
        *,
        body: Tags201511Request | Tags201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AddTags1ErrorBody]:
        """Attaches tags to an existing Elasticsearch domain. Tags are a set of case-sensitive key value pairs. An
        Elasticsearch domain may have up to 10 tags. See Tagging Amazon Elasticsearch Service Domains for more
        information.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Tags201511Request | Tags201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=add_tags1_error_mapper,
            request_options=request_options,
        )

    def list_tags(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsResponse, ListTagsErrorBody]:
        """Returns all resource tags for an Amazon OpenSearch Service domain, data source, or application. For more
        information, see Tagging Amazon OpenSearch Service resources.

        Args:
            arn: Amazon Resource Name (ARN) for the domain, data source, or application to view tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/tags"),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsResponse],
            error_mapper=list_tags_error_mapper,
            request_options=request_options,
        )

    def list_tags1(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EsListTagsResponse, ListTags1ErrorBody]:
        """Returns all tags for the given Elasticsearch domain.

        Args:
            arn: Specify the ARN for the Elasticsearch domain to which the tags are attached that you want to view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/tags"),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsListTagsResponse],
            error_mapper=list_tags1_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource2(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceTagsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResource2ErrorBody]:
        """Returns the tags for an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource2_error_mapper,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags(
        self,
        *,
        body: Tags202111Request | Tags202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AddTagsErrorBody]:
        """Attaches tags to an existing Amazon OpenSearch Service domain, data source, or application. Tags are a set of
        case-sensitive key-value pairs. A domain, data source, or application can have up to 10 tags. For more
        information, see Tagging Amazon OpenSearch Service resources.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Tags202111Request | Tags202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=add_tags_error_mapper,
            request_options=request_options,
        )

    async def add_tags1(
        self,
        *,
        body: Tags201511Request | Tags201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AddTags1ErrorBody]:
        """Attaches tags to an existing Elasticsearch domain. Tags are a set of case-sensitive key value pairs. An
        Elasticsearch domain may have up to 10 tags. See Tagging Amazon Elasticsearch Service Domains for more
        information.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Tags201511Request | Tags201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=add_tags1_error_mapper,
            request_options=request_options,
        )

    async def list_tags(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsResponse, ListTagsErrorBody]:
        """Returns all resource tags for an Amazon OpenSearch Service domain, data source, or application. For more
        information, see Tagging Amazon OpenSearch Service resources.

        Args:
            arn: Amazon Resource Name (ARN) for the domain, data source, or application to view tags for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/tags"),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsResponse],
            error_mapper=list_tags_error_mapper,
            request_options=request_options,
        )

    async def list_tags1(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EsListTagsResponse, ListTags1ErrorBody]:
        """Returns all tags for the given Elasticsearch domain.

        Args:
            arn: Specify the ARN for the Elasticsearch domain to which the tags are attached that you want to view.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/tags"),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsListTagsResponse],
            error_mapper=list_tags1_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource2(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceTagsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResource2ErrorBody]:
        """Returns the tags for an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource2_error_mapper,
            request_options=request_options,
        )
