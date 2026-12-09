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
from ..errors.add_data_source_error import AddDataSourceErrorBody, add_data_source_error_mapper
from ..errors.delete_data_source_error import DeleteDataSourceErrorBody, delete_data_source_error_mapper
from ..errors.get_data_source_error import GetDataSourceErrorBody, get_data_source_error_mapper
from ..errors.list_data_sources_error import ListDataSourcesErrorBody, list_data_sources_error_mapper
from ..errors.update_data_source_error import UpdateDataSourceErrorBody, update_data_source_error_mapper
from ..models.add_data_source_response import AddDataSourceResponse
from ..models.delete_data_source_response import DeleteDataSourceResponse
from ..models.get_data_source_response import GetDataSourceResponse
from ..models.list_data_sources_response import ListDataSourcesResponse
from ..models.opensearch_domain_data_source202111_request import (
    OpensearchDomainDataSource202111Request,
    OpensearchDomainDataSource202111RequestDict,
)
from ..models.opensearch_domain_data_source202111_request_update_data_source import (
    OpensearchDomainDataSource202111RequestUpdateDataSource,
    OpensearchDomainDataSource202111RequestUpdateDataSourceDict,
)
from ..models.update_data_source_response import UpdateDataSourceResponse
from ..server.server import Server


class DataSourceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataSourceApiWithRawResponse(client, server, auth)

    def add_data_source(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainDataSource202111Request | OpensearchDomainDataSource202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddDataSourceResponse:
        """Creates a new direct-query data source to the specified domain. For more information, see Creating Amazon
        OpenSearch Service data source integrations with Amazon S3.

        Args:
            domain_name: The name of the domain to add the data source to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DependencyFailureException DisabledOperationException;
                LimitExceededException; ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | DependencyFailureException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.add_data_source(domain_name, body=body, request_options=request_options))

    def delete_data_source(
        self, domain_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDataSourceResponse:
        """Deletes a direct-query data source. For more information, see Deleting an Amazon OpenSearch Service data
        source with Amazon S3.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | DependencyFailureException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_data_source(domain_name, name, request_options=request_options))

    def get_data_source(
        self, domain_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDataSourceResponse:
        """Retrieves information about a direct query data source.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | DependencyFailureException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.get_data_source(domain_name, name, request_options=request_options))

    def list_data_sources(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListDataSourcesResponse:
        """Lists direct-query data sources for a specific domain. For more information, see For more information, see
        Working with Amazon OpenSearch Service direct queries with Amazon S3.

        Args:
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | DependencyFailureException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.list_data_sources(domain_name, request_options=request_options))

    def update_data_source(
        self,
        domain_name: str,
        name: str,
        *,
        body: (
            OpensearchDomainDataSource202111RequestUpdateDataSource
            | OpensearchDomainDataSource202111RequestUpdateDataSourceDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDataSourceResponse:
        """Updates a direct-query data source. For more information, see Working with Amazon OpenSearch Service data
        source integrations with Amazon S3.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | DependencyFailureException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.update_data_source(domain_name, name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DataSourceApiWithRawResponse:
        return self._with_raw_response


class AsyncDataSourceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataSourceApiWithRawResponse(client, server, auth)

    async def add_data_source(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainDataSource202111Request | OpensearchDomainDataSource202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddDataSourceResponse:
        """Creates a new direct-query data source to the specified domain. For more information, see Creating Amazon
        OpenSearch Service data source integrations with Amazon S3.

        Args:
            domain_name: The name of the domain to add the data source to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DependencyFailureException DisabledOperationException;
                LimitExceededException; ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | DependencyFailureException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.add_data_source(domain_name, body=body, request_options=request_options)
        )

    async def delete_data_source(
        self, domain_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDataSourceResponse:
        """Deletes a direct-query data source. For more information, see Deleting an Amazon OpenSearch Service data
        source with Amazon S3.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | DependencyFailureException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_data_source(domain_name, name, request_options=request_options)
        )

    async def get_data_source(
        self, domain_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDataSourceResponse:
        """Retrieves information about a direct query data source.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | DependencyFailureException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.get_data_source(domain_name, name, request_options=request_options))

    async def list_data_sources(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListDataSourcesResponse:
        """Lists direct-query data sources for a specific domain. For more information, see For more information, see
        Working with Amazon OpenSearch Service direct queries with Amazon S3.

        Args:
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | DependencyFailureException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.list_data_sources(domain_name, request_options=request_options))

    async def update_data_source(
        self,
        domain_name: str,
        name: str,
        *,
        body: (
            OpensearchDomainDataSource202111RequestUpdateDataSource
            | OpensearchDomainDataSource202111RequestUpdateDataSourceDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDataSourceResponse:
        """Updates a direct-query data source. For more information, see Working with Amazon OpenSearch Service data
        source integrations with Amazon S3.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DependencyFailureException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | DependencyFailureException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_data_source(
                domain_name, name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataSourceApiWithRawResponse:
        return self._with_raw_response


class DataSourceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_data_source(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainDataSource202111Request | OpensearchDomainDataSource202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddDataSourceResponse, AddDataSourceErrorBody]:
        """Creates a new direct-query data source to the specified domain. For more information, see Creating Amazon
        OpenSearch Service data source integrations with Amazon S3.

        Args:
            domain_name: The name of the domain to add the data source to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dataSource"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchDomainDataSource202111Request | OpensearchDomainDataSource202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AddDataSourceResponse],
            error_mapper=add_data_source_error_mapper,
            request_options=request_options,
        )

    def delete_data_source(
        self, domain_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDataSourceResponse, DeleteDataSourceErrorBody]:
        """Deletes a direct-query data source. For more information, see Deleting an Amazon OpenSearch Service data
        source with Amazon S3.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDataSourceResponse],
            error_mapper=delete_data_source_error_mapper,
            request_options=request_options,
        )

    def get_data_source(
        self, domain_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSourceResponse, GetDataSourceErrorBody]:
        """Retrieves information about a direct query data source.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDataSourceResponse],
            error_mapper=get_data_source_error_mapper,
            request_options=request_options,
        )

    def list_data_sources(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListDataSourcesResponse, ListDataSourcesErrorBody]:
        """Lists direct-query data sources for a specific domain. For more information, see For more information, see
        Working with Amazon OpenSearch Service direct queries with Amazon S3.

        Args:
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dataSource"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSourcesResponse],
            error_mapper=list_data_sources_error_mapper,
            request_options=request_options,
        )

    def update_data_source(
        self,
        domain_name: str,
        name: str,
        *,
        body: (
            OpensearchDomainDataSource202111RequestUpdateDataSource
            | OpensearchDomainDataSource202111RequestUpdateDataSourceDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataSourceResponse, UpdateDataSourceErrorBody]:
        """Updates a direct-query data source. For more information, see Working with Amazon OpenSearch Service data
        source integrations with Amazon S3.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainDataSource202111RequestUpdateDataSource
                    | OpensearchDomainDataSource202111RequestUpdateDataSourceDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDataSourceResponse],
            error_mapper=update_data_source_error_mapper,
            request_options=request_options,
        )


class AsyncDataSourceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_data_source(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainDataSource202111Request | OpensearchDomainDataSource202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddDataSourceResponse, AddDataSourceErrorBody]:
        """Creates a new direct-query data source to the specified domain. For more information, see Creating Amazon
        OpenSearch Service data source integrations with Amazon S3.

        Args:
            domain_name: The name of the domain to add the data source to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dataSource"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchDomainDataSource202111Request | OpensearchDomainDataSource202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AddDataSourceResponse],
            error_mapper=add_data_source_error_mapper,
            request_options=request_options,
        )

    async def delete_data_source(
        self, domain_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDataSourceResponse, DeleteDataSourceErrorBody]:
        """Deletes a direct-query data source. For more information, see Deleting an Amazon OpenSearch Service data
        source with Amazon S3.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDataSourceResponse],
            error_mapper=delete_data_source_error_mapper,
            request_options=request_options,
        )

    async def get_data_source(
        self, domain_name: str, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDataSourceResponse, GetDataSourceErrorBody]:
        """Retrieves information about a direct query data source.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDataSourceResponse],
            error_mapper=get_data_source_error_mapper,
            request_options=request_options,
        )

    async def list_data_sources(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListDataSourcesResponse, ListDataSourcesErrorBody]:
        """Lists direct-query data sources for a specific domain. For more information, see For more information, see
        Working with Amazon OpenSearch Service direct queries with Amazon S3.

        Args:
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dataSource"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSourcesResponse],
            error_mapper=list_data_sources_error_mapper,
            request_options=request_options,
        )

    async def update_data_source(
        self,
        domain_name: str,
        name: str,
        *,
        body: (
            OpensearchDomainDataSource202111RequestUpdateDataSource
            | OpensearchDomainDataSource202111RequestUpdateDataSourceDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataSourceResponse, UpdateDataSourceErrorBody]:
        """Updates a direct-query data source. For more information, see Working with Amazon OpenSearch Service data
        source integrations with Amazon S3.

        Args:
            domain_name: The name of the domain.
            name: The name of the data source to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dataSource/{Name}"
            ),
            path_params=[param[str]("DomainName", domain_name), param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainDataSource202111RequestUpdateDataSource
                    | OpensearchDomainDataSource202111RequestUpdateDataSourceDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDataSourceResponse],
            error_mapper=update_data_source_error_mapper,
            request_options=request_options,
        )
