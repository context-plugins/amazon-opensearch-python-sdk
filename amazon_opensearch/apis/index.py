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
from ..errors.create_index_amazon_open_search_service_index_api_error import (
    CreateIndexAmazonOpenSearchServiceIndexApiErrorBody,
    create_index_amazon_open_search_service_index_api_error_mapper,
)
from ..errors.create_index_error import CreateIndexErrorBody, create_index_error_mapper
from ..errors.delete_index_amazon_open_search_service_index_api_error import (
    DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody,
    delete_index_amazon_open_search_service_index_api_error_mapper,
)
from ..errors.delete_index_error import DeleteIndexErrorBody, delete_index_error_mapper
from ..errors.get_index_amazon_open_search_service_index_api_error import (
    GetIndexAmazonOpenSearchServiceIndexApiErrorBody,
    get_index_amazon_open_search_service_index_api_error_mapper,
)
from ..errors.get_index_error import GetIndexErrorBody, get_index_error_mapper
from ..errors.update_index_amazon_open_search_service_index_api_error import (
    UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody,
    update_index_amazon_open_search_service_index_api_error_mapper,
)
from ..errors.update_index_error import UpdateIndexErrorBody, update_index_error_mapper
from ..models.create_index_response import CreateIndexResponse
from ..models.delete_index_response import DeleteIndexResponse
from ..models.enums.x_amz_target_amazon_open_search_service_index_api import (
    XAmzTargetAmazonOpenSearchServiceIndexApiOrStr,
)
from ..models.enums.x_amz_target_delete_index import XAmzTargetDeleteIndexOrStr
from ..models.enums.x_amz_target_get_index import XAmzTargetGetIndexOrStr
from ..models.enums.x_amz_target_update_index import XAmzTargetUpdateIndexOrStr
from ..models.get_index_response import GetIndexResponse
from ..models.opensearch_domain_index202111_request import (
    OpensearchDomainIndex202111Request,
    OpensearchDomainIndex202111RequestDict,
)
from ..models.opensearch_domain_index202111_request_update_index import (
    OpensearchDomainIndex202111RequestUpdateIndex,
    OpensearchDomainIndex202111RequestUpdateIndexDict,
)
from ..models.update_index_response import UpdateIndexResponse
from ..server.server import Server


class Index:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IndexWithRawResponse(client, server, auth)

    def create_index(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainIndex202111Request | OpensearchDomainIndex202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIndexResponse:
        """Creates an OpenSearch index with optional automatic semantic enrichment for specified text fields. Automatic
        semantic enrichment enables semantic search capabilities without requiring machine learning expertise, improving
        search relevance by up to 20% by understanding search intent and contextual meaning beyond keyword matching. The
        semantic enrichment process has zero impact on search latency as sparse encodings are stored directly within the
        index during indexing. For more information, see Automatic semantic enrichment.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DependencyFailureException DisabledOperationException;
                ResourceAlreadyExistsException; ResourceNotFoundException InternalException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DisabledOperationException | DependencyFailureException | ThrottlingException | InternalException |
                RawError``."""
        return unwrap(self._with_raw_response.create_index(domain_name, body=body, request_options=request_options))

    def create_index_amazon_open_search_service_index_api(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIndexApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an index within an OpenSearch Serverless collection. Unlike other OpenSearch indexes, indexes created
        by this API are automatically configured to conduct automatic semantic enrichment ingestion and search. For more
        information, see About automatic semantic enrichment in the OpenSearch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_index_amazon_open_search_service_index_api(
                x_amz_target, request_options=request_options
            ),
        )

    def delete_index(
        self, domain_name: str, index_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteIndexResponse:
        """Deletes an OpenSearch index. This operation permanently removes the index and cannot be undone.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | DisabledOperationException | DependencyFailureException
                | ThrottlingException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_index(domain_name, index_name, request_options=request_options))

    def delete_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an index from an OpenSearch Serverless collection. Be aware that the index might be configured to
        conduct automatic semantic enrichment ingestion and search. For more information, see About automatic semantic
        enrichment.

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
            self._with_raw_response.delete_index_amazon_open_search_service_index_api(
                x_amz_target, request_options=request_options
            ),
        )

    def get_index(
        self, domain_name: str, index_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIndexResponse:
        """Retrieves information about an OpenSearch index including its schema and semantic enrichment configuration.
        Use this operation to view the current index structure and semantic search settings.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | DisabledOperationException | DependencyFailureException
                | ThrottlingException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.get_index(domain_name, index_name, request_options=request_options))

    def get_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetGetIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about an index in an OpenSearch Serverless collection, including its schema definition.
        The index might be configured to conduct automatic semantic enrichment ingestion and search. For more
        information, see About automatic semantic enrichment.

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
            self._with_raw_response.get_index_amazon_open_search_service_index_api(
                x_amz_target, request_options=request_options
            ),
        )

    def update_index(
        self,
        domain_name: str,
        index_name: str,
        *,
        body: (
            OpensearchDomainIndex202111RequestUpdateIndex | OpensearchDomainIndex202111RequestUpdateIndexDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateIndexResponse:
        """Updates an existing OpenSearch index schema and semantic enrichment configuration. This operation allows
        modification of field mappings and semantic search settings for text fields. Changes to semantic enrichment
        configuration will apply to newly ingested documents.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | DisabledOperationException | DependencyFailureException
                | ThrottlingException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.update_index(domain_name, index_name, body=body, request_options=request_options)
        )

    def update_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing index in an OpenSearch Serverless collection. This operation allows you to modify the
        index schema, including adding new fields or changing field mappings. You can also enable automatic semantic
        enrichment ingestion and search. For more information, see About automatic semantic enrichment.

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
            self._with_raw_response.update_index_amazon_open_search_service_index_api(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> IndexWithRawResponse:
        return self._with_raw_response


class AsyncIndex:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIndexWithRawResponse(client, server, auth)

    async def create_index(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainIndex202111Request | OpensearchDomainIndex202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIndexResponse:
        """Creates an OpenSearch index with optional automatic semantic enrichment for specified text fields. Automatic
        semantic enrichment enables semantic search capabilities without requiring machine learning expertise, improving
        search relevance by up to 20% by understanding search intent and contextual meaning beyond keyword matching. The
        semantic enrichment process has zero impact on search latency as sparse encodings are stored directly within the
        index during indexing. For more information, see Automatic semantic enrichment.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DependencyFailureException DisabledOperationException;
                ResourceAlreadyExistsException; ResourceNotFoundException InternalException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DisabledOperationException | DependencyFailureException | ThrottlingException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_index(domain_name, body=body, request_options=request_options)
        )

    async def create_index_amazon_open_search_service_index_api(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIndexApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an index within an OpenSearch Serverless collection. Unlike other OpenSearch indexes, indexes created
        by this API are automatically configured to conduct automatic semantic enrichment ingestion and search. For more
        information, see About automatic semantic enrichment in the OpenSearch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_index_amazon_open_search_service_index_api(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_index(
        self, domain_name: str, index_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteIndexResponse:
        """Deletes an OpenSearch index. This operation permanently removes the index and cannot be undone.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | DisabledOperationException | DependencyFailureException
                | ThrottlingException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_index(domain_name, index_name, request_options=request_options)
        )

    async def delete_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an index from an OpenSearch Serverless collection. Be aware that the index might be configured to
        conduct automatic semantic enrichment ingestion and search. For more information, see About automatic semantic
        enrichment.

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
            await self._with_raw_response.delete_index_amazon_open_search_service_index_api(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_index(
        self, domain_name: str, index_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIndexResponse:
        """Retrieves information about an OpenSearch index including its schema and semantic enrichment configuration.
        Use this operation to view the current index structure and semantic search settings.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | DisabledOperationException | DependencyFailureException
                | ThrottlingException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.get_index(domain_name, index_name, request_options=request_options))

    async def get_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetGetIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about an index in an OpenSearch Serverless collection, including its schema definition.
        The index might be configured to conduct automatic semantic enrichment ingestion and search. For more
        information, see About automatic semantic enrichment.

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
            await self._with_raw_response.get_index_amazon_open_search_service_index_api(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_index(
        self,
        domain_name: str,
        index_name: str,
        *,
        body: (
            OpensearchDomainIndex202111RequestUpdateIndex | OpensearchDomainIndex202111RequestUpdateIndexDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateIndexResponse:
        """Updates an existing OpenSearch index schema and semantic enrichment configuration. This operation allows
        modification of field mappings and semantic search settings for text fields. Changes to semantic enrichment
        configuration will apply to newly ingested documents.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | DisabledOperationException | DependencyFailureException
                | ThrottlingException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_index(
                domain_name, index_name, body=body, request_options=request_options
            ),
        )

    async def update_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing index in an OpenSearch Serverless collection. This operation allows you to modify the
        index schema, including adding new fields or changing field mappings. You can also enable automatic semantic
        enrichment ingestion and search. For more information, see About automatic semantic enrichment.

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
            await self._with_raw_response.update_index_amazon_open_search_service_index_api(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIndexWithRawResponse:
        return self._with_raw_response


class IndexWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_index(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainIndex202111Request | OpensearchDomainIndex202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIndexResponse, CreateIndexErrorBody]:
        """Creates an OpenSearch index with optional automatic semantic enrichment for specified text fields. Automatic
        semantic enrichment enables semantic search capabilities without requiring machine learning expertise, improving
        search relevance by up to 20% by understanding search intent and contextual meaning beyond keyword matching. The
        semantic enrichment process has zero impact on search latency as sparse encodings are stored directly within the
        index during indexing. For more information, see Automatic semantic enrichment.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/index"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchDomainIndex202111Request | OpensearchDomainIndex202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIndexResponse],
            error_mapper=create_index_error_mapper,
            request_options=request_options,
        )

    def create_index_amazon_open_search_service_index_api(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIndexApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateIndexAmazonOpenSearchServiceIndexApiErrorBody]:
        """Creates an index within an OpenSearch Serverless collection. Unlike other OpenSearch indexes, indexes created
        by this API are automatically configured to conduct automatic semantic enrichment ingestion and search. For more
        information, see About automatic semantic enrichment in the OpenSearch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateIndex"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceIndexApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_index_amazon_open_search_service_index_api_error_mapper,
            request_options=request_options,
        )

    def delete_index(
        self, domain_name: str, index_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteIndexResponse, DeleteIndexErrorBody]:
        """Deletes an OpenSearch index. This operation permanently removes the index and cannot be undone.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("IndexName", index_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteIndexResponse],
            error_mapper=delete_index_error_mapper,
            request_options=request_options,
        )

    def delete_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody]:
        """Deletes an index from an OpenSearch Serverless collection. Be aware that the index might be configured to
        conduct automatic semantic enrichment ingestion and search. For more information, see About automatic semantic
        enrichment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIndex"),
            headers=[
                param[XAmzTargetDeleteIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_index_amazon_open_search_service_index_api_error_mapper,
            request_options=request_options,
        )

    def get_index(
        self, domain_name: str, index_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIndexResponse, GetIndexErrorBody]:
        """Retrieves information about an OpenSearch index including its schema and semantic enrichment configuration.
        Use this operation to view the current index structure and semantic search settings.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("IndexName", index_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIndexResponse],
            error_mapper=get_index_error_mapper,
            request_options=request_options,
        )

    def get_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetGetIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetIndexAmazonOpenSearchServiceIndexApiErrorBody]:
        """Retrieves information about an index in an OpenSearch Serverless collection, including its schema definition.
        The index might be configured to conduct automatic semantic enrichment ingestion and search. For more
        information, see About automatic semantic enrichment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetIndex"),
            headers=[
                param[XAmzTargetGetIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_index_amazon_open_search_service_index_api_error_mapper,
            request_options=request_options,
        )

    def update_index(
        self,
        domain_name: str,
        index_name: str,
        *,
        body: (
            OpensearchDomainIndex202111RequestUpdateIndex | OpensearchDomainIndex202111RequestUpdateIndexDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIndexResponse, UpdateIndexErrorBody]:
        """Updates an existing OpenSearch index schema and semantic enrichment configuration. This operation allows
        modification of field mappings and semantic search settings for text fields. Changes to semantic enrichment
        configuration will apply to newly ingested documents.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("IndexName", index_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchDomainIndex202111RequestUpdateIndex | OpensearchDomainIndex202111RequestUpdateIndexDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateIndexResponse],
            error_mapper=update_index_error_mapper,
            request_options=request_options,
        )

    def update_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody]:
        """Updates an existing index in an OpenSearch Serverless collection. This operation allows you to modify the
        index schema, including adding new fields or changing field mappings. You can also enable automatic semantic
        enrichment ingestion and search. For more information, see About automatic semantic enrichment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateIndex"),
            headers=[
                param[XAmzTargetUpdateIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_index_amazon_open_search_service_index_api_error_mapper,
            request_options=request_options,
        )


class AsyncIndexWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_index(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainIndex202111Request | OpensearchDomainIndex202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIndexResponse, CreateIndexErrorBody]:
        """Creates an OpenSearch index with optional automatic semantic enrichment for specified text fields. Automatic
        semantic enrichment enables semantic search capabilities without requiring machine learning expertise, improving
        search relevance by up to 20% by understanding search intent and contextual meaning beyond keyword matching. The
        semantic enrichment process has zero impact on search latency as sparse encodings are stored directly within the
        index during indexing. For more information, see Automatic semantic enrichment.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/index"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchDomainIndex202111Request | OpensearchDomainIndex202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIndexResponse],
            error_mapper=create_index_error_mapper,
            request_options=request_options,
        )

    async def create_index_amazon_open_search_service_index_api(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceIndexApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateIndexAmazonOpenSearchServiceIndexApiErrorBody]:
        """Creates an index within an OpenSearch Serverless collection. Unlike other OpenSearch indexes, indexes created
        by this API are automatically configured to conduct automatic semantic enrichment ingestion and search. For more
        information, see About automatic semantic enrichment in the OpenSearch User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateIndex"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceIndexApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_index_amazon_open_search_service_index_api_error_mapper,
            request_options=request_options,
        )

    async def delete_index(
        self, domain_name: str, index_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteIndexResponse, DeleteIndexErrorBody]:
        """Deletes an OpenSearch index. This operation permanently removes the index and cannot be undone.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("IndexName", index_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteIndexResponse],
            error_mapper=delete_index_error_mapper,
            request_options=request_options,
        )

    async def delete_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetDeleteIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteIndexAmazonOpenSearchServiceIndexApiErrorBody]:
        """Deletes an index from an OpenSearch Serverless collection. Be aware that the index might be configured to
        conduct automatic semantic enrichment ingestion and search. For more information, see About automatic semantic
        enrichment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIndex"),
            headers=[
                param[XAmzTargetDeleteIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_index_amazon_open_search_service_index_api_error_mapper,
            request_options=request_options,
        )

    async def get_index(
        self, domain_name: str, index_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIndexResponse, GetIndexErrorBody]:
        """Retrieves information about an OpenSearch index including its schema and semantic enrichment configuration.
        Use this operation to view the current index structure and semantic search settings.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to retrieve information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("IndexName", index_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIndexResponse],
            error_mapper=get_index_error_mapper,
            request_options=request_options,
        )

    async def get_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetGetIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetIndexAmazonOpenSearchServiceIndexApiErrorBody]:
        """Retrieves information about an index in an OpenSearch Serverless collection, including its schema definition.
        The index might be configured to conduct automatic semantic enrichment ingestion and search. For more
        information, see About automatic semantic enrichment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetIndex"),
            headers=[
                param[XAmzTargetGetIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_index_amazon_open_search_service_index_api_error_mapper,
            request_options=request_options,
        )

    async def update_index(
        self,
        domain_name: str,
        index_name: str,
        *,
        body: (
            OpensearchDomainIndex202111RequestUpdateIndex | OpensearchDomainIndex202111RequestUpdateIndexDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateIndexResponse, UpdateIndexErrorBody]:
        """Updates an existing OpenSearch index schema and semantic enrichment configuration. This operation allows
        modification of field mappings and semantic search settings for text fields. Changes to semantic enrichment
        configuration will apply to newly ingested documents.

        Args:
            domain_name: Value sent with the request.
            index_name: The name of the index to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/index/{IndexName}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("IndexName", index_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchDomainIndex202111RequestUpdateIndex | OpensearchDomainIndex202111RequestUpdateIndexDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateIndexResponse],
            error_mapper=update_index_error_mapper,
            request_options=request_options,
        )

    async def update_index_amazon_open_search_service_index_api(
        self, x_amz_target: XAmzTargetUpdateIndexOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateIndexAmazonOpenSearchServiceIndexApiErrorBody]:
        """Updates an existing index in an OpenSearch Serverless collection. This operation allows you to modify the
        index schema, including adding new fields or changing field mappings. You can also enable automatic semantic
        enrichment ingestion and search. For more information, see About automatic semantic enrichment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateIndex"),
            headers=[
                param[XAmzTargetUpdateIndexOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_index_amazon_open_search_service_index_api_error_mapper,
            request_options=request_options,
        )
