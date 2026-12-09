from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_domain_names1_error import ListDomainNames1ErrorBody, list_domain_names1_error_mapper
from ..errors.list_domain_names_error import ListDomainNamesErrorBody, list_domain_names_error_mapper
from ..errors.list_domains_for_package1_error import (
    ListDomainsForPackage1ErrorBody,
    list_domains_for_package1_error_mapper,
)
from ..errors.list_domains_for_package_error import (
    ListDomainsForPackageErrorBody,
    list_domains_for_package_error_mapper,
)
from ..errors.list_packages_for_domain1_error import (
    ListPackagesForDomain1ErrorBody,
    list_packages_for_domain1_error_mapper,
)
from ..errors.list_packages_for_domain_error import (
    ListPackagesForDomainErrorBody,
    list_packages_for_domain_error_mapper,
)
from ..models.enums.engine_type_list_domain_names import EngineTypeListDomainNamesOrStr
from ..models.es_list_domain_names_response import EsListDomainNamesResponse
from ..models.es_list_domains_for_package_response import EsListDomainsForPackageResponse
from ..models.es_list_packages_for_domain_response import EsListPackagesForDomainResponse
from ..models.list_domain_names_response import ListDomainNamesResponse
from ..models.list_domains_for_package_response import ListDomainsForPackageResponse
from ..models.list_packages_for_domain_response import ListPackagesForDomainResponse
from ..server.server import Server


class Domain:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainWithRawResponse(client, server, auth)

    def list_domain_names(
        self,
        *,
        engine_type: EngineTypeListDomainNamesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDomainNamesResponse:
        """Returns the names of all Amazon OpenSearch Service domains owned by the current user in the active Region.

        Args:
            engine_type: Filters the output by domain engine type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ``error`` is ``BaseExceptionModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_domain_names(engine_type=engine_type, request_options=request_options)
        )

    def list_domain_names1(
        self,
        *,
        engine_type: EngineTypeListDomainNamesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EsListDomainNamesResponse:
        """Returns the name of all Elasticsearch domains owned by the current user's account.

        Args:
            engine_type: Optional parameter to filter the output by domain engine type. Acceptable values are
                'Elasticsearch' and 'OpenSearch'.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ``error`` is ``BaseExceptionModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_domain_names1(engine_type=engine_type, request_options=request_options)
        )

    def list_domains_for_package(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDomainsForPackageResponse:
        """Lists all Amazon OpenSearch Service domains associated with a given package. For more information, see Custom
        packages for Amazon OpenSearch Service.

        Args:
            package_id: The unique identifier of the package for which to list associated domains.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListDomainsForPackage operation returns a nextToken, you can include the
                returned nextToken in subsequent ListDomainsForPackage operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_domains_for_package(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_domains_for_package1(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EsListDomainsForPackageResponse:
        """Lists all Amazon ES domains associated with the package.

        Args:
            package_id: The package for which to list domains.
            max_results: Limits results to a maximum number of domains.
            next_token: Used for pagination. Only necessary if a previous API call includes a non-null NextToken value.
                If provided, returns results for the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_domains_for_package1(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_packages_for_domain(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPackagesForDomainResponse:
        """Lists all packages associated with an Amazon OpenSearch Service domain. For more information, see Custom
        packages for Amazon OpenSearch Service.

        Args:
            domain_name: The name of the domain for which you want to list associated packages.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListPackagesForDomain operation returns a nextToken, you can include the
                returned nextToken in subsequent ListPackagesForDomain operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_packages_for_domain(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_packages_for_domain1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EsListPackagesForDomainResponse:
        """Lists all packages associated with the Amazon ES domain.

        Args:
            domain_name: The name of the domain for which you want to list associated packages.
            max_results: Limits results to a maximum number of packages.
            next_token: Used for pagination. Only necessary if a previous API call includes a non-null NextToken value.
                If provided, returns results for the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_packages_for_domain1(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DomainWithRawResponse:
        return self._with_raw_response


class AsyncDomain:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainWithRawResponse(client, server, auth)

    async def list_domain_names(
        self,
        *,
        engine_type: EngineTypeListDomainNamesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDomainNamesResponse:
        """Returns the names of all Amazon OpenSearch Service domains owned by the current user in the active Region.

        Args:
            engine_type: Filters the output by domain engine type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ``error`` is ``BaseExceptionModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_domain_names(engine_type=engine_type, request_options=request_options)
        )

    async def list_domain_names1(
        self,
        *,
        engine_type: EngineTypeListDomainNamesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EsListDomainNamesResponse:
        """Returns the name of all Elasticsearch domains owned by the current user's account.

        Args:
            engine_type: Optional parameter to filter the output by domain engine type. Acceptable values are
                'Elasticsearch' and 'OpenSearch'.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ``error`` is ``BaseExceptionModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_domain_names1(engine_type=engine_type, request_options=request_options)
        )

    async def list_domains_for_package(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDomainsForPackageResponse:
        """Lists all Amazon OpenSearch Service domains associated with a given package. For more information, see Custom
        packages for Amazon OpenSearch Service.

        Args:
            package_id: The unique identifier of the package for which to list associated domains.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListDomainsForPackage operation returns a nextToken, you can include the
                returned nextToken in subsequent ListDomainsForPackage operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_domains_for_package(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_domains_for_package1(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EsListDomainsForPackageResponse:
        """Lists all Amazon ES domains associated with the package.

        Args:
            package_id: The package for which to list domains.
            max_results: Limits results to a maximum number of domains.
            next_token: Used for pagination. Only necessary if a previous API call includes a non-null NextToken value.
                If provided, returns results for the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_domains_for_package1(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_packages_for_domain(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPackagesForDomainResponse:
        """Lists all packages associated with an Amazon OpenSearch Service domain. For more information, see Custom
        packages for Amazon OpenSearch Service.

        Args:
            domain_name: The name of the domain for which you want to list associated packages.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListPackagesForDomain operation returns a nextToken, you can include the
                returned nextToken in subsequent ListPackagesForDomain operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_packages_for_domain(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_packages_for_domain1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EsListPackagesForDomainResponse:
        """Lists all packages associated with the Amazon ES domain.

        Args:
            domain_name: The name of the domain for which you want to list associated packages.
            max_results: Limits results to a maximum number of packages.
            next_token: Used for pagination. Only necessary if a previous API call includes a non-null NextToken value.
                If provided, returns results for the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_packages_for_domain1(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDomainWithRawResponse:
        return self._with_raw_response


class DomainWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_domain_names(
        self,
        *,
        engine_type: EngineTypeListDomainNamesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainNamesResponse, ListDomainNamesErrorBody]:
        """Returns the names of all Amazon OpenSearch Service domains owned by the current user in the active Region.

        Args:
            engine_type: Filters the output by domain engine type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/domain"),
            query_params=[param[EngineTypeListDomainNamesOrStr | None]("engineType", engine_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDomainNamesResponse],
            error_mapper=list_domain_names_error_mapper,
            request_options=request_options,
        )

    def list_domain_names1(
        self,
        *,
        engine_type: EngineTypeListDomainNamesOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListDomainNamesResponse, ListDomainNames1ErrorBody]:
        """Returns the name of all Elasticsearch domains owned by the current user's account.

        Args:
            engine_type: Optional parameter to filter the output by domain engine type. Acceptable values are
                'Elasticsearch' and 'OpenSearch'.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/domain"),
            query_params=[param[EngineTypeListDomainNamesOrStr | None]("engineType", engine_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsListDomainNamesResponse],
            error_mapper=list_domain_names1_error_mapper,
            request_options=request_options,
        )

    def list_domains_for_package(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainsForPackageResponse, ListDomainsForPackageErrorBody]:
        """Lists all Amazon OpenSearch Service domains associated with a given package. For more information, see Custom
        packages for Amazon OpenSearch Service.

        Args:
            package_id: The unique identifier of the package for which to list associated domains.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListDomainsForPackage operation returns a nextToken, you can include the
                returned nextToken in subsequent ListDomainsForPackage operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/{PackageID}/domains"
            ),
            path_params=[param[str]("PackageID", package_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDomainsForPackageResponse],
            error_mapper=list_domains_for_package_error_mapper,
            request_options=request_options,
        )

    def list_domains_for_package1(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListDomainsForPackageResponse, ListDomainsForPackage1ErrorBody]:
        """Lists all Amazon ES domains associated with the package.

        Args:
            package_id: The package for which to list domains.
            max_results: Limits results to a maximum number of domains.
            next_token: Used for pagination. Only necessary if a previous API call includes a non-null NextToken value.
                If provided, returns results for the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/{PackageID}/domains"
            ),
            path_params=[param[str]("PackageID", package_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsListDomainsForPackageResponse],
            error_mapper=list_domains_for_package1_error_mapper,
            request_options=request_options,
        )

    def list_packages_for_domain(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackagesForDomainResponse, ListPackagesForDomainErrorBody]:
        """Lists all packages associated with an Amazon OpenSearch Service domain. For more information, see Custom
        packages for Amazon OpenSearch Service.

        Args:
            domain_name: The name of the domain for which you want to list associated packages.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListPackagesForDomain operation returns a nextToken, you can include the
                returned nextToken in subsequent ListPackagesForDomain operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/domain/{DomainName}/packages"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPackagesForDomainResponse],
            error_mapper=list_packages_for_domain_error_mapper,
            request_options=request_options,
        )

    def list_packages_for_domain1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListPackagesForDomainResponse, ListPackagesForDomain1ErrorBody]:
        """Lists all packages associated with the Amazon ES domain.

        Args:
            domain_name: The name of the domain for which you want to list associated packages.
            max_results: Limits results to a maximum number of packages.
            next_token: Used for pagination. Only necessary if a previous API call includes a non-null NextToken value.
                If provided, returns results for the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/domain/{DomainName}/packages"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsListPackagesForDomainResponse],
            error_mapper=list_packages_for_domain1_error_mapper,
            request_options=request_options,
        )


class AsyncDomainWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_domain_names(
        self,
        *,
        engine_type: EngineTypeListDomainNamesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainNamesResponse, ListDomainNamesErrorBody]:
        """Returns the names of all Amazon OpenSearch Service domains owned by the current user in the active Region.

        Args:
            engine_type: Filters the output by domain engine type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/domain"),
            query_params=[param[EngineTypeListDomainNamesOrStr | None]("engineType", engine_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDomainNamesResponse],
            error_mapper=list_domain_names_error_mapper,
            request_options=request_options,
        )

    async def list_domain_names1(
        self,
        *,
        engine_type: EngineTypeListDomainNamesOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListDomainNamesResponse, ListDomainNames1ErrorBody]:
        """Returns the name of all Elasticsearch domains owned by the current user's account.

        Args:
            engine_type: Optional parameter to filter the output by domain engine type. Acceptable values are
                'Elasticsearch' and 'OpenSearch'.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/domain"),
            query_params=[param[EngineTypeListDomainNamesOrStr | None]("engineType", engine_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsListDomainNamesResponse],
            error_mapper=list_domain_names1_error_mapper,
            request_options=request_options,
        )

    async def list_domains_for_package(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainsForPackageResponse, ListDomainsForPackageErrorBody]:
        """Lists all Amazon OpenSearch Service domains associated with a given package. For more information, see Custom
        packages for Amazon OpenSearch Service.

        Args:
            package_id: The unique identifier of the package for which to list associated domains.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListDomainsForPackage operation returns a nextToken, you can include the
                returned nextToken in subsequent ListDomainsForPackage operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/{PackageID}/domains"
            ),
            path_params=[param[str]("PackageID", package_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDomainsForPackageResponse],
            error_mapper=list_domains_for_package_error_mapper,
            request_options=request_options,
        )

    async def list_domains_for_package1(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListDomainsForPackageResponse, ListDomainsForPackage1ErrorBody]:
        """Lists all Amazon ES domains associated with the package.

        Args:
            package_id: The package for which to list domains.
            max_results: Limits results to a maximum number of domains.
            next_token: Used for pagination. Only necessary if a previous API call includes a non-null NextToken value.
                If provided, returns results for the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/{PackageID}/domains"
            ),
            path_params=[param[str]("PackageID", package_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsListDomainsForPackageResponse],
            error_mapper=list_domains_for_package1_error_mapper,
            request_options=request_options,
        )

    async def list_packages_for_domain(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackagesForDomainResponse, ListPackagesForDomainErrorBody]:
        """Lists all packages associated with an Amazon OpenSearch Service domain. For more information, see Custom
        packages for Amazon OpenSearch Service.

        Args:
            domain_name: The name of the domain for which you want to list associated packages.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListPackagesForDomain operation returns a nextToken, you can include the
                returned nextToken in subsequent ListPackagesForDomain operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/domain/{DomainName}/packages"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPackagesForDomainResponse],
            error_mapper=list_packages_for_domain_error_mapper,
            request_options=request_options,
        )

    async def list_packages_for_domain1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListPackagesForDomainResponse, ListPackagesForDomain1ErrorBody]:
        """Lists all packages associated with the Amazon ES domain.

        Args:
            domain_name: The name of the domain for which you want to list associated packages.
            max_results: Limits results to a maximum number of packages.
            next_token: Used for pagination. Only necessary if a previous API call includes a non-null NextToken value.
                If provided, returns results for the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/domain/{DomainName}/packages"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsListPackagesForDomainResponse],
            error_mapper=list_packages_for_domain1_error_mapper,
            request_options=request_options,
        )
