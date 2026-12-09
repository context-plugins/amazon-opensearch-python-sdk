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
from ..errors.cancel_domain_config_change1_error import (
    CancelDomainConfigChange1ErrorBody,
    cancel_domain_config_change1_error_mapper,
)
from ..errors.cancel_domain_config_change_error import (
    CancelDomainConfigChangeErrorBody,
    cancel_domain_config_change_error_mapper,
)
from ..errors.describe_domain_config_error import DescribeDomainConfigErrorBody, describe_domain_config_error_mapper
from ..errors.describe_elasticsearch_domain_config_error import (
    DescribeElasticsearchDomainConfigErrorBody,
    describe_elasticsearch_domain_config_error_mapper,
)
from ..errors.update_domain_config_error import UpdateDomainConfigErrorBody, update_domain_config_error_mapper
from ..errors.update_elasticsearch_domain_config_error import (
    UpdateElasticsearchDomainConfigErrorBody,
    update_elasticsearch_domain_config_error_mapper,
)
from ..models.cancel_domain_config_change_response import CancelDomainConfigChangeResponse
from ..models.describe_domain_config_response import DescribeDomainConfigResponse
from ..models.describe_elasticsearch_domain_config_response import DescribeElasticsearchDomainConfigResponse
from ..models.es_domain_config201511_request import EsDomainConfig201511Request, EsDomainConfig201511RequestDict
from ..models.es_domain_config_cancel201511_request import (
    EsDomainConfigCancel201511Request,
    EsDomainConfigCancel201511RequestDict,
)
from ..models.opensearch_domain_config202111_request import (
    OpensearchDomainConfig202111Request,
    OpensearchDomainConfig202111RequestDict,
)
from ..models.opensearch_domain_config_cancel202111_request import (
    OpensearchDomainConfigCancel202111Request,
    OpensearchDomainConfigCancel202111RequestDict,
)
from ..models.update_domain_config_response import UpdateDomainConfigResponse
from ..models.update_elasticsearch_domain_config_response import UpdateElasticsearchDomainConfigResponse
from ..server.server import Server


class Config:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfigWithRawResponse(client, server, auth)

    def cancel_domain_config_change(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainConfigCancel202111Request | OpensearchDomainConfigCancel202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelDomainConfigChangeResponse:
        """Cancels a pending configuration change on an Amazon OpenSearch Service domain.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.cancel_domain_config_change(domain_name, body=body, request_options=request_options)
        )

    def cancel_domain_config_change1(
        self,
        domain_name: str,
        *,
        body: EsDomainConfigCancel201511Request | EsDomainConfigCancel201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelDomainConfigChangeResponse:
        """Cancels a pending configuration change on an Amazon OpenSearch Service domain.

        Args:
            domain_name: Name of the OpenSearch Service domain configuration request to cancel.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.cancel_domain_config_change1(
                domain_name, body=body, request_options=request_options
            ),
        )

    def describe_domain_config(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDomainConfigResponse:
        """Returns the configuration of an Amazon OpenSearch Service domain.

        Args:
            domain_name: Name of the OpenSearch Service domain configuration that you want to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.describe_domain_config(domain_name, request_options=request_options))

    def describe_elasticsearch_domain_config(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeElasticsearchDomainConfigResponse:
        """Provides cluster configuration information about the specified Elasticsearch domain, such as the state,
        creation date, update version, and update date for cluster options.

        Args:
            domain_name: The Elasticsearch domain that you want to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_elasticsearch_domain_config(domain_name, request_options=request_options)
        )

    def update_domain_config(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainConfig202111Request | OpensearchDomainConfig202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDomainConfigResponse:
        """Modifies the cluster configuration of the specified Amazon OpenSearch Service domain.

        Args:
            domain_name: The name of the domain that you're updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | InvalidTypeException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_domain_config(domain_name, body=body, request_options=request_options)
        )

    def update_elasticsearch_domain_config(
        self,
        domain_name: str,
        *,
        body: EsDomainConfig201511Request | EsDomainConfig201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateElasticsearchDomainConfigResponse:
        """Modifies the cluster configuration of the specified Elasticsearch domain, setting as setting the instance
        type and the number of instances.

        Args:
            domain_name: The name of the Elasticsearch domain that you are updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | InvalidTypeException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_elasticsearch_domain_config(
                domain_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ConfigWithRawResponse:
        return self._with_raw_response


class AsyncConfig:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfigWithRawResponse(client, server, auth)

    async def cancel_domain_config_change(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainConfigCancel202111Request | OpensearchDomainConfigCancel202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelDomainConfigChangeResponse:
        """Cancels a pending configuration change on an Amazon OpenSearch Service domain.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_domain_config_change(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def cancel_domain_config_change1(
        self,
        domain_name: str,
        *,
        body: EsDomainConfigCancel201511Request | EsDomainConfigCancel201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelDomainConfigChangeResponse:
        """Cancels a pending configuration change on an Amazon OpenSearch Service domain.

        Args:
            domain_name: Name of the OpenSearch Service domain configuration request to cancel.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_domain_config_change1(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def describe_domain_config(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDomainConfigResponse:
        """Returns the configuration of an Amazon OpenSearch Service domain.

        Args:
            domain_name: Name of the OpenSearch Service domain configuration that you want to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_domain_config(domain_name, request_options=request_options)
        )

    async def describe_elasticsearch_domain_config(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeElasticsearchDomainConfigResponse:
        """Provides cluster configuration information about the specified Elasticsearch domain, such as the state,
        creation date, update version, and update date for cluster options.

        Args:
            domain_name: The Elasticsearch domain that you want to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_elasticsearch_domain_config(
                domain_name, request_options=request_options
            ),
        )

    async def update_domain_config(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainConfig202111Request | OpensearchDomainConfig202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDomainConfigResponse:
        """Modifies the cluster configuration of the specified Amazon OpenSearch Service domain.

        Args:
            domain_name: The name of the domain that you're updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | InvalidTypeException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_domain_config(domain_name, body=body, request_options=request_options)
        )

    async def update_elasticsearch_domain_config(
        self,
        domain_name: str,
        *,
        body: EsDomainConfig201511Request | EsDomainConfig201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateElasticsearchDomainConfigResponse:
        """Modifies the cluster configuration of the specified Elasticsearch domain, setting as setting the instance
        type and the number of instances.

        Args:
            domain_name: The name of the Elasticsearch domain that you are updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | InvalidTypeException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_elasticsearch_domain_config(
                domain_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConfigWithRawResponse:
        return self._with_raw_response


class ConfigWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_domain_config_change(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainConfigCancel202111Request | OpensearchDomainConfigCancel202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelDomainConfigChangeResponse, CancelDomainConfigChangeErrorBody]:
        """Cancels a pending configuration change on an Amazon OpenSearch Service domain.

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
                "/2021-01-01/opensearch/domain/{DomainName}/config/cancel"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchDomainConfigCancel202111Request | OpensearchDomainConfigCancel202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelDomainConfigChangeResponse],
            error_mapper=cancel_domain_config_change_error_mapper,
            request_options=request_options,
        )

    def cancel_domain_config_change1(
        self,
        domain_name: str,
        *,
        body: EsDomainConfigCancel201511Request | EsDomainConfigCancel201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelDomainConfigChangeResponse, CancelDomainConfigChange1ErrorBody]:
        """Cancels a pending configuration change on an Amazon OpenSearch Service domain.

        Args:
            domain_name: Name of the OpenSearch Service domain configuration request to cancel.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/config/cancel"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsDomainConfigCancel201511Request | EsDomainConfigCancel201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelDomainConfigChangeResponse],
            error_mapper=cancel_domain_config_change1_error_mapper,
            request_options=request_options,
        )

    def describe_domain_config(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainConfigResponse, DescribeDomainConfigErrorBody]:
        """Returns the configuration of an Amazon OpenSearch Service domain.

        Args:
            domain_name: Name of the OpenSearch Service domain configuration that you want to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/config"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainConfigResponse],
            error_mapper=describe_domain_config_error_mapper,
            request_options=request_options,
        )

    def describe_elasticsearch_domain_config(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeElasticsearchDomainConfigResponse, DescribeElasticsearchDomainConfigErrorBody]:
        """Provides cluster configuration information about the specified Elasticsearch domain, such as the state,
        creation date, update version, and update date for cluster options.

        Args:
            domain_name: The Elasticsearch domain that you want to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/config"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeElasticsearchDomainConfigResponse],
            error_mapper=describe_elasticsearch_domain_config_error_mapper,
            request_options=request_options,
        )

    def update_domain_config(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainConfig202111Request | OpensearchDomainConfig202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainConfigResponse, UpdateDomainConfigErrorBody]:
        """Modifies the cluster configuration of the specified Amazon OpenSearch Service domain.

        Args:
            domain_name: The name of the domain that you're updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/config"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchDomainConfig202111Request | OpensearchDomainConfig202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDomainConfigResponse],
            error_mapper=update_domain_config_error_mapper,
            request_options=request_options,
        )

    def update_elasticsearch_domain_config(
        self,
        domain_name: str,
        *,
        body: EsDomainConfig201511Request | EsDomainConfig201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateElasticsearchDomainConfigResponse, UpdateElasticsearchDomainConfigErrorBody]:
        """Modifies the cluster configuration of the specified Elasticsearch domain, setting as setting the instance
        type and the number of instances.

        Args:
            domain_name: The name of the Elasticsearch domain that you are updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/config"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsDomainConfig201511Request | EsDomainConfig201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateElasticsearchDomainConfigResponse],
            error_mapper=update_elasticsearch_domain_config_error_mapper,
            request_options=request_options,
        )


class AsyncConfigWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_domain_config_change(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainConfigCancel202111Request | OpensearchDomainConfigCancel202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelDomainConfigChangeResponse, CancelDomainConfigChangeErrorBody]:
        """Cancels a pending configuration change on an Amazon OpenSearch Service domain.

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
                "/2021-01-01/opensearch/domain/{DomainName}/config/cancel"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchDomainConfigCancel202111Request | OpensearchDomainConfigCancel202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelDomainConfigChangeResponse],
            error_mapper=cancel_domain_config_change_error_mapper,
            request_options=request_options,
        )

    async def cancel_domain_config_change1(
        self,
        domain_name: str,
        *,
        body: EsDomainConfigCancel201511Request | EsDomainConfigCancel201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelDomainConfigChangeResponse, CancelDomainConfigChange1ErrorBody]:
        """Cancels a pending configuration change on an Amazon OpenSearch Service domain.

        Args:
            domain_name: Name of the OpenSearch Service domain configuration request to cancel.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/config/cancel"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsDomainConfigCancel201511Request | EsDomainConfigCancel201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelDomainConfigChangeResponse],
            error_mapper=cancel_domain_config_change1_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_config(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainConfigResponse, DescribeDomainConfigErrorBody]:
        """Returns the configuration of an Amazon OpenSearch Service domain.

        Args:
            domain_name: Name of the OpenSearch Service domain configuration that you want to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/config"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainConfigResponse],
            error_mapper=describe_domain_config_error_mapper,
            request_options=request_options,
        )

    async def describe_elasticsearch_domain_config(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeElasticsearchDomainConfigResponse, DescribeElasticsearchDomainConfigErrorBody]:
        """Provides cluster configuration information about the specified Elasticsearch domain, such as the state,
        creation date, update version, and update date for cluster options.

        Args:
            domain_name: The Elasticsearch domain that you want to get information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/config"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeElasticsearchDomainConfigResponse],
            error_mapper=describe_elasticsearch_domain_config_error_mapper,
            request_options=request_options,
        )

    async def update_domain_config(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainConfig202111Request | OpensearchDomainConfig202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainConfigResponse, UpdateDomainConfigErrorBody]:
        """Modifies the cluster configuration of the specified Amazon OpenSearch Service domain.

        Args:
            domain_name: The name of the domain that you're updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/config"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchDomainConfig202111Request | OpensearchDomainConfig202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDomainConfigResponse],
            error_mapper=update_domain_config_error_mapper,
            request_options=request_options,
        )

    async def update_elasticsearch_domain_config(
        self,
        domain_name: str,
        *,
        body: EsDomainConfig201511Request | EsDomainConfig201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateElasticsearchDomainConfigResponse, UpdateElasticsearchDomainConfigErrorBody]:
        """Modifies the cluster configuration of the specified Elasticsearch domain, setting as setting the instance
        type and the number of instances.

        Args:
            domain_name: The name of the Elasticsearch domain that you are updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/config"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsDomainConfig201511Request | EsDomainConfig201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateElasticsearchDomainConfigResponse],
            error_mapper=update_elasticsearch_domain_config_error_mapper,
            request_options=request_options,
        )
