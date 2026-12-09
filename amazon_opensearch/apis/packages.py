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
from ..errors.associate_package_amazon_open_search_service_packages_api_error import (
    AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody,
    associate_package_amazon_open_search_service_packages_api_error_mapper,
)
from ..errors.associate_package_error import AssociatePackageErrorBody, associate_package_error_mapper
from ..errors.associate_packages_error import AssociatePackagesErrorBody, associate_packages_error_mapper
from ..errors.create_package1_error import CreatePackage1ErrorBody, create_package1_error_mapper
from ..errors.create_package_error import CreatePackageErrorBody, create_package_error_mapper
from ..errors.delete_package1_error import DeletePackage1ErrorBody, delete_package1_error_mapper
from ..errors.delete_package_error import DeletePackageErrorBody, delete_package_error_mapper
from ..errors.describe_packages1_error import DescribePackages1ErrorBody, describe_packages1_error_mapper
from ..errors.describe_packages_error import DescribePackagesErrorBody, describe_packages_error_mapper
from ..errors.dissociate_package1_error import DissociatePackage1ErrorBody, dissociate_package1_error_mapper
from ..errors.dissociate_package_error import DissociatePackageErrorBody, dissociate_package_error_mapper
from ..errors.dissociate_packages_error import DissociatePackagesErrorBody, dissociate_packages_error_mapper
from ..errors.get_package_version_history2_error import (
    GetPackageVersionHistory2ErrorBody,
    get_package_version_history2_error_mapper,
)
from ..errors.get_package_version_history12_error import (
    GetPackageVersionHistory12ErrorBody,
    get_package_version_history12_error_mapper,
)
from ..errors.list_domains_for_package2_error import (
    ListDomainsForPackage2ErrorBody,
    list_domains_for_package2_error_mapper,
)
from ..errors.list_domains_for_package12_error import (
    ListDomainsForPackage12ErrorBody,
    list_domains_for_package12_error_mapper,
)
from ..errors.list_packages_for_domain2_error import (
    ListPackagesForDomain2ErrorBody,
    list_packages_for_domain2_error_mapper,
)
from ..errors.list_packages_for_domain12_error import (
    ListPackagesForDomain12ErrorBody,
    list_packages_for_domain12_error_mapper,
)
from ..errors.update_package1_error import UpdatePackage1ErrorBody, update_package1_error_mapper
from ..errors.update_package_error import UpdatePackageErrorBody, update_package_error_mapper
from ..errors.update_package_scope_error import UpdatePackageScopeErrorBody, update_package_scope_error_mapper
from ..models.associate_package_response import AssociatePackageResponse
from ..models.associate_packages_response import AssociatePackagesResponse
from ..models.create_package_response import CreatePackageResponse
from ..models.delete_package_response import DeletePackageResponse
from ..models.describe_packages_response import DescribePackagesResponse
from ..models.dissociate_package_response import DissociatePackageResponse
from ..models.dissociate_packages_response import DissociatePackagesResponse
from ..models.es_describe_packages_response import EsDescribePackagesResponse
from ..models.es_get_package_version_history_response import EsGetPackageVersionHistoryResponse
from ..models.es_list_domains_for_package_response import EsListDomainsForPackageResponse
from ..models.es_list_packages_for_domain_response import EsListPackagesForDomainResponse
from ..models.get_package_version_history_response import GetPackageVersionHistoryResponse
from ..models.list_domains_for_package_response import ListDomainsForPackageResponse
from ..models.list_packages_for_domain_response import ListPackagesForDomainResponse
from ..models.packages201511_request import Packages201511Request, Packages201511RequestDict
from ..models.packages202111_request import Packages202111Request, Packages202111RequestDict
from ..models.packages_associate202111_request import PackagesAssociate202111Request, PackagesAssociate202111RequestDict
from ..models.packages_associate_multiple202111_request import (
    PackagesAssociateMultiple202111Request,
    PackagesAssociateMultiple202111RequestDict,
)
from ..models.packages_describe201511_request import PackagesDescribe201511Request, PackagesDescribe201511RequestDict
from ..models.packages_describe202111_request import PackagesDescribe202111Request, PackagesDescribe202111RequestDict
from ..models.packages_dissociate_multiple202111_request import (
    PackagesDissociateMultiple202111Request,
    PackagesDissociateMultiple202111RequestDict,
)
from ..models.packages_update201511_request import PackagesUpdate201511Request, PackagesUpdate201511RequestDict
from ..models.packages_update202111_request import PackagesUpdate202111Request, PackagesUpdate202111RequestDict
from ..models.packages_update_scope202111_request import (
    PackagesUpdateScope202111Request,
    PackagesUpdateScope202111RequestDict,
)
from ..models.update_package_response import UpdatePackageResponse
from ..models.update_package_scope_response import UpdatePackageScopeResponse
from ..server.server import Server


class Packages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PackagesWithRawResponse(client, server, auth)

    def associate_package(
        self,
        package_id: str,
        domain_name: str,
        *,
        body: PackagesAssociate202111Request | PackagesAssociate202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociatePackageResponse:
        """Associates a package with an Amazon OpenSearch Service domain. For more information, see Custom packages for
        Amazon OpenSearch Service.

        Args:
            package_id: Internal ID of the package to associate with a domain. Use DescribePackages to find this value.
            domain_name: Name of the domain to associate the package with.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_package(
                package_id, domain_name, body=body, request_options=request_options
            ),
        )

    def associate_package_amazon_open_search_service_packages_api(
        self, package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AssociatePackageResponse:
        """Associates a package with an Amazon ES domain.

        Args:
            package_id: Internal ID of the package that you want to associate with a domain. Use DescribePackages to
                find this value.
            domain_name: Name of the domain that you want to associate the package with.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_package_amazon_open_search_service_packages_api(
                package_id, domain_name, request_options=request_options
            ),
        )

    def associate_packages(
        self,
        *,
        body: PackagesAssociateMultiple202111Request | PackagesAssociateMultiple202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociatePackagesResponse:
        """Operation in the Amazon OpenSearch Service API for associating multiple packages with a domain
        simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ConflictException; DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | ConflictException |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.associate_packages(body=body, request_options=request_options))

    def create_package(
        self,
        *,
        body: Packages202111Request | Packages202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePackageResponse:
        """Creates a package for use with Amazon OpenSearch Service domains. For more information, see Custom packages
        for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException InvalidTypeException;
                LimitExceededException; ResourceAlreadyExistsException ``error`` is ``BaseExceptionModel |
                AccessDeniedException | InvalidTypeException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.create_package(body=body, request_options=request_options))

    def create_package1(
        self,
        *,
        body: Packages201511Request | Packages201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePackageResponse:
        """Create a package for use with Amazon ES domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException InvalidTypeException;
                LimitExceededException; ResourceAlreadyExistsException ``error`` is ``BaseExceptionModel |
                AccessDeniedException | InvalidTypeException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.create_package1(body=body, request_options=request_options))

    def delete_package(
        self, package_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeletePackageResponse:
        """Deletes an Amazon OpenSearch Service package. For more information, see Custom packages for Amazon OpenSearch
        Service.

        Args:
            package_id: The internal ID of the package you want to delete. Use DescribePackages to find this value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_package(package_id, request_options=request_options))

    def delete_package1(
        self, package_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeletePackageResponse:
        """Delete the package.

        Args:
            package_id: Internal ID of the package that you want to delete. Use DescribePackages to find this value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_package1(package_id, request_options=request_options))

    def describe_packages(
        self,
        *,
        body: PackagesDescribe202111Request | PackagesDescribe202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribePackagesResponse:
        """Describes all packages available to OpenSearch Service. For more information, see Custom packages for Amazon
        OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.describe_packages(body=body, request_options=request_options))

    def describe_packages1(
        self,
        *,
        body: PackagesDescribe201511Request | PackagesDescribe201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EsDescribePackagesResponse:
        """Describes all packages available to Amazon ES. Includes options for filtering, limiting the number of
        results, and pagination.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.describe_packages1(body=body, request_options=request_options))

    def dissociate_package(
        self, package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DissociatePackageResponse:
        """Removes a package from the specified Amazon OpenSearch Service domain. The package can't be in use with any
        OpenSearch index for the dissociation to succeed. The package is still available in OpenSearch Service for
        association later. For more information, see Custom packages for Amazon OpenSearch Service.

        Args:
            package_id: Internal ID of the package to dissociate from the domain. Use ListPackagesForDomain to find this
                value.
            domain_name: Name of the domain to dissociate the package from.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.dissociate_package(package_id, domain_name, request_options=request_options)
        )

    def dissociate_package1(
        self, package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DissociatePackageResponse:
        """Dissociates a package from the Amazon ES domain.

        Args:
            package_id: Internal ID of the package that you want to associate with a domain. Use DescribePackages to
                find this value.
            domain_name: Name of the domain that you want to associate the package with.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.dissociate_package1(package_id, domain_name, request_options=request_options)
        )

    def dissociate_packages(
        self,
        *,
        body: PackagesDissociateMultiple202111Request | PackagesDissociateMultiple202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DissociatePackagesResponse:
        """Dissociates multiple packages from a domain simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ConflictException; DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | ConflictException |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.dissociate_packages(body=body, request_options=request_options))

    def get_package_version_history12(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EsGetPackageVersionHistoryResponse:
        """Returns a list of versions of the package, along with their creation time and commit message.

        Args:
            package_id: Returns an audit history of versions of the package.
            max_results: Limits results to a maximum number of versions.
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
            self._with_raw_response.get_package_version_history12(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def get_package_version_history2(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPackageVersionHistoryResponse:
        """Returns a list of Amazon OpenSearch Service package versions, along with their creation time, commit message,
        and plugin properties (if the package is a zip plugin package). For more information, see Custom packages for
        Amazon OpenSearch Service.

        Args:
            package_id: The unique identifier of the package.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial GetPackageVersionHistory operation returns a nextToken, you can include the
                returned nextToken in subsequent GetPackageVersionHistory operations, which returns results in the next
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
            self._with_raw_response.get_package_version_history2(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_domains_for_package12(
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
            self._with_raw_response.list_domains_for_package12(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_domains_for_package2(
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
            self._with_raw_response.list_domains_for_package2(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_packages_for_domain12(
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
            self._with_raw_response.list_packages_for_domain12(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_packages_for_domain2(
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
            self._with_raw_response.list_packages_for_domain2(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_package(
        self,
        *,
        body: PackagesUpdate202111Request | PackagesUpdate202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePackageResponse:
        """Updates a package for use with Amazon OpenSearch Service domains. For more information, see Custom packages
        for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                LimitExceededException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.update_package(body=body, request_options=request_options))

    def update_package1(
        self,
        *,
        body: PackagesUpdate201511Request | PackagesUpdate201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePackageResponse:
        """Updates a package for use with Amazon ES domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                LimitExceededException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.update_package1(body=body, request_options=request_options))

    def update_package_scope(
        self,
        *,
        body: PackagesUpdateScope202111Request | PackagesUpdateScope202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePackageScopeResponse:
        """Updates the scope of a package. Scope of the package defines users who can view and associate a package.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(self._with_raw_response.update_package_scope(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PackagesWithRawResponse:
        return self._with_raw_response


class AsyncPackages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPackagesWithRawResponse(client, server, auth)

    async def associate_package(
        self,
        package_id: str,
        domain_name: str,
        *,
        body: PackagesAssociate202111Request | PackagesAssociate202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociatePackageResponse:
        """Associates a package with an Amazon OpenSearch Service domain. For more information, see Custom packages for
        Amazon OpenSearch Service.

        Args:
            package_id: Internal ID of the package to associate with a domain. Use DescribePackages to find this value.
            domain_name: Name of the domain to associate the package with.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_package(
                package_id, domain_name, body=body, request_options=request_options
            ),
        )

    async def associate_package_amazon_open_search_service_packages_api(
        self, package_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AssociatePackageResponse:
        """Associates a package with an Amazon ES domain.

        Args:
            package_id: Internal ID of the package that you want to associate with a domain. Use DescribePackages to
                find this value.
            domain_name: Name of the domain that you want to associate the package with.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_package_amazon_open_search_service_packages_api(
                package_id, domain_name, request_options=request_options
            ),
        )

    async def associate_packages(
        self,
        *,
        body: PackagesAssociateMultiple202111Request | PackagesAssociateMultiple202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociatePackagesResponse:
        """Operation in the Amazon OpenSearch Service API for associating multiple packages with a domain
        simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ConflictException; DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | ConflictException |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.associate_packages(body=body, request_options=request_options))

    async def create_package(
        self,
        *,
        body: Packages202111Request | Packages202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePackageResponse:
        """Creates a package for use with Amazon OpenSearch Service domains. For more information, see Custom packages
        for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException InvalidTypeException;
                LimitExceededException; ResourceAlreadyExistsException ``error`` is ``BaseExceptionModel |
                AccessDeniedException | InvalidTypeException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.create_package(body=body, request_options=request_options))

    async def create_package1(
        self,
        *,
        body: Packages201511Request | Packages201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePackageResponse:
        """Create a package for use with Amazon ES domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException InvalidTypeException;
                LimitExceededException; ResourceAlreadyExistsException ``error`` is ``BaseExceptionModel |
                AccessDeniedException | InvalidTypeException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.create_package1(body=body, request_options=request_options))

    async def delete_package(
        self, package_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeletePackageResponse:
        """Deletes an Amazon OpenSearch Service package. For more information, see Custom packages for Amazon OpenSearch
        Service.

        Args:
            package_id: The internal ID of the package you want to delete. Use DescribePackages to find this value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.delete_package(package_id, request_options=request_options))

    async def delete_package1(
        self, package_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeletePackageResponse:
        """Delete the package.

        Args:
            package_id: Internal ID of the package that you want to delete. Use DescribePackages to find this value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.delete_package1(package_id, request_options=request_options))

    async def describe_packages(
        self,
        *,
        body: PackagesDescribe202111Request | PackagesDescribe202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribePackagesResponse:
        """Describes all packages available to OpenSearch Service. For more information, see Custom packages for Amazon
        OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.describe_packages(body=body, request_options=request_options))

    async def describe_packages1(
        self,
        *,
        body: PackagesDescribe201511Request | PackagesDescribe201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EsDescribePackagesResponse:
        """Describes all packages available to Amazon ES. Includes options for filtering, limiting the number of
        results, and pagination.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.describe_packages1(body=body, request_options=request_options))

    async def dissociate_package(
        self, package_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DissociatePackageResponse:
        """Removes a package from the specified Amazon OpenSearch Service domain. The package can't be in use with any
        OpenSearch index for the dissociation to succeed. The package is still available in OpenSearch Service for
        association later. For more information, see Custom packages for Amazon OpenSearch Service.

        Args:
            package_id: Internal ID of the package to dissociate from the domain. Use ListPackagesForDomain to find this
                value.
            domain_name: Name of the domain to dissociate the package from.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.dissociate_package(package_id, domain_name, request_options=request_options)
        )

    async def dissociate_package1(
        self, package_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DissociatePackageResponse:
        """Dissociates a package from the Amazon ES domain.

        Args:
            package_id: Internal ID of the package that you want to associate with a domain. Use DescribePackages to
                find this value.
            domain_name: Name of the domain that you want to associate the package with.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.dissociate_package1(package_id, domain_name, request_options=request_options)
        )

    async def dissociate_packages(
        self,
        *,
        body: PackagesDissociateMultiple202111Request | PackagesDissociateMultiple202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DissociatePackagesResponse:
        """Dissociates multiple packages from a domain simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ConflictException; DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | ConflictException |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.dissociate_packages(body=body, request_options=request_options))

    async def get_package_version_history12(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EsGetPackageVersionHistoryResponse:
        """Returns a list of versions of the package, along with their creation time and commit message.

        Args:
            package_id: Returns an audit history of versions of the package.
            max_results: Limits results to a maximum number of versions.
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
            await self._with_raw_response.get_package_version_history12(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def get_package_version_history2(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPackageVersionHistoryResponse:
        """Returns a list of Amazon OpenSearch Service package versions, along with their creation time, commit message,
        and plugin properties (if the package is a zip plugin package). For more information, see Custom packages for
        Amazon OpenSearch Service.

        Args:
            package_id: The unique identifier of the package.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial GetPackageVersionHistory operation returns a nextToken, you can include the
                returned nextToken in subsequent GetPackageVersionHistory operations, which returns results in the next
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
            await self._with_raw_response.get_package_version_history2(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_domains_for_package12(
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
            await self._with_raw_response.list_domains_for_package12(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_domains_for_package2(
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
            await self._with_raw_response.list_domains_for_package2(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_packages_for_domain12(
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
            await self._with_raw_response.list_packages_for_domain12(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_packages_for_domain2(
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
            await self._with_raw_response.list_packages_for_domain2(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_package(
        self,
        *,
        body: PackagesUpdate202111Request | PackagesUpdate202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePackageResponse:
        """Updates a package for use with Amazon OpenSearch Service domains. For more information, see Custom packages
        for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                LimitExceededException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.update_package(body=body, request_options=request_options))

    async def update_package1(
        self,
        *,
        body: PackagesUpdate201511Request | PackagesUpdate201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePackageResponse:
        """Updates a package for use with Amazon ES domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException InternalException LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                LimitExceededException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.update_package1(body=body, request_options=request_options))

    async def update_package_scope(
        self,
        *,
        body: PackagesUpdateScope202111Request | PackagesUpdateScope202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePackageScopeResponse:
        """Updates the scope of a package. Scope of the package defines users who can view and associate a package.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(await self._with_raw_response.update_package_scope(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPackagesWithRawResponse:
        return self._with_raw_response


class PackagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_package(
        self,
        package_id: str,
        domain_name: str,
        *,
        body: PackagesAssociate202111Request | PackagesAssociate202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociatePackageResponse, AssociatePackageErrorBody]:
        """Associates a package with an Amazon OpenSearch Service domain. For more information, see Custom packages for
        Amazon OpenSearch Service.

        Args:
            package_id: Internal ID of the package to associate with a domain. Use DescribePackages to find this value.
            domain_name: Name of the domain to associate the package with.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/associate/{PackageID}/{DomainName}"
            ),
            path_params=[param[str]("PackageID", package_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesAssociate202111Request | PackagesAssociate202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociatePackageResponse],
            error_mapper=associate_package_error_mapper,
            request_options=request_options,
        )

    def associate_package_amazon_open_search_service_packages_api(
        self, package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AssociatePackageResponse, AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody]:
        """Associates a package with an Amazon ES domain.

        Args:
            package_id: Internal ID of the package that you want to associate with a domain. Use DescribePackages to
                find this value.
            domain_name: Name of the domain that you want to associate the package with.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/associate/{PackageID}/{DomainName}"
            ),
            path_params=[param[str]("PackageID", package_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociatePackageResponse],
            error_mapper=associate_package_amazon_open_search_service_packages_api_error_mapper,
            request_options=request_options,
        )

    def associate_packages(
        self,
        *,
        body: PackagesAssociateMultiple202111Request | PackagesAssociateMultiple202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociatePackagesResponse, AssociatePackagesErrorBody]:
        """Operation in the Amazon OpenSearch Service API for associating multiple packages with a domain
        simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/associateMultiple"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesAssociateMultiple202111Request | PackagesAssociateMultiple202111RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociatePackagesResponse],
            error_mapper=associate_packages_error_mapper,
            request_options=request_options,
        )

    def create_package(
        self,
        *,
        body: Packages202111Request | Packages202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePackageResponse, CreatePackageErrorBody]:
        """Creates a package for use with Amazon OpenSearch Service domains. For more information, see Custom packages
        for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/packages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Packages202111Request | Packages202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePackageResponse],
            error_mapper=create_package_error_mapper,
            request_options=request_options,
        )

    def create_package1(
        self,
        *,
        body: Packages201511Request | Packages201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePackageResponse, CreatePackage1ErrorBody]:
        """Create a package for use with Amazon ES domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/packages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Packages201511Request | Packages201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePackageResponse],
            error_mapper=create_package1_error_mapper,
            request_options=request_options,
        )

    def delete_package(
        self, package_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePackageResponse, DeletePackageErrorBody]:
        """Deletes an Amazon OpenSearch Service package. For more information, see Custom packages for Amazon OpenSearch
        Service.

        Args:
            package_id: The internal ID of the package you want to delete. Use DescribePackages to find this value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/{PackageID}"
            ),
            path_params=[param[str]("PackageID", package_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePackageResponse],
            error_mapper=delete_package_error_mapper,
            request_options=request_options,
        )

    def delete_package1(
        self, package_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePackageResponse, DeletePackage1ErrorBody]:
        """Delete the package.

        Args:
            package_id: Internal ID of the package that you want to delete. Use DescribePackages to find this value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/{PackageID}"
            ),
            path_params=[param[str]("PackageID", package_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePackageResponse],
            error_mapper=delete_package1_error_mapper,
            request_options=request_options,
        )

    def describe_packages(
        self,
        *,
        body: PackagesDescribe202111Request | PackagesDescribe202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribePackagesResponse, DescribePackagesErrorBody]:
        """Describes all packages available to OpenSearch Service. For more information, see Custom packages for Amazon
        OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/describe"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesDescribe202111Request | PackagesDescribe202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePackagesResponse],
            error_mapper=describe_packages_error_mapper,
            request_options=request_options,
        )

    def describe_packages1(
        self,
        *,
        body: PackagesDescribe201511Request | PackagesDescribe201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EsDescribePackagesResponse, DescribePackages1ErrorBody]:
        """Describes all packages available to Amazon ES. Includes options for filtering, limiting the number of
        results, and pagination.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/describe"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesDescribe201511Request | PackagesDescribe201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsDescribePackagesResponse],
            error_mapper=describe_packages1_error_mapper,
            request_options=request_options,
        )

    def dissociate_package(
        self, package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DissociatePackageResponse, DissociatePackageErrorBody]:
        """Removes a package from the specified Amazon OpenSearch Service domain. The package can't be in use with any
        OpenSearch index for the dissociation to succeed. The package is still available in OpenSearch Service for
        association later. For more information, see Custom packages for Amazon OpenSearch Service.

        Args:
            package_id: Internal ID of the package to dissociate from the domain. Use ListPackagesForDomain to find this
                value.
            domain_name: Name of the domain to dissociate the package from.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/dissociate/{PackageID}/{DomainName}"
            ),
            path_params=[param[str]("PackageID", package_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DissociatePackageResponse],
            error_mapper=dissociate_package_error_mapper,
            request_options=request_options,
        )

    def dissociate_package1(
        self, package_id: str, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DissociatePackageResponse, DissociatePackage1ErrorBody]:
        """Dissociates a package from the Amazon ES domain.

        Args:
            package_id: Internal ID of the package that you want to associate with a domain. Use DescribePackages to
                find this value.
            domain_name: Name of the domain that you want to associate the package with.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/dissociate/{PackageID}/{DomainName}"
            ),
            path_params=[param[str]("PackageID", package_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DissociatePackageResponse],
            error_mapper=dissociate_package1_error_mapper,
            request_options=request_options,
        )

    def dissociate_packages(
        self,
        *,
        body: PackagesDissociateMultiple202111Request | PackagesDissociateMultiple202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DissociatePackagesResponse, DissociatePackagesErrorBody]:
        """Dissociates multiple packages from a domain simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/dissociateMultiple"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PackagesDissociateMultiple202111Request | PackagesDissociateMultiple202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DissociatePackagesResponse],
            error_mapper=dissociate_packages_error_mapper,
            request_options=request_options,
        )

    def get_package_version_history12(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EsGetPackageVersionHistoryResponse, GetPackageVersionHistory12ErrorBody]:
        """Returns a list of versions of the package, along with their creation time and commit message.

        Args:
            package_id: Returns an audit history of versions of the package.
            max_results: Limits results to a maximum number of versions.
            next_token: Used for pagination. Only necessary if a previous API call includes a non-null NextToken value.
                If provided, returns results for the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/{PackageID}/history"
            ),
            path_params=[param[str]("PackageID", package_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsGetPackageVersionHistoryResponse],
            error_mapper=get_package_version_history12_error_mapper,
            request_options=request_options,
        )

    def get_package_version_history2(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPackageVersionHistoryResponse, GetPackageVersionHistory2ErrorBody]:
        """Returns a list of Amazon OpenSearch Service package versions, along with their creation time, commit message,
        and plugin properties (if the package is a zip plugin package). For more information, see Custom packages for
        Amazon OpenSearch Service.

        Args:
            package_id: The unique identifier of the package.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial GetPackageVersionHistory operation returns a nextToken, you can include the
                returned nextToken in subsequent GetPackageVersionHistory operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/{PackageID}/history"
            ),
            path_params=[param[str]("PackageID", package_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPackageVersionHistoryResponse],
            error_mapper=get_package_version_history2_error_mapper,
            request_options=request_options,
        )

    def list_domains_for_package12(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListDomainsForPackageResponse, ListDomainsForPackage12ErrorBody]:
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
            error_mapper=list_domains_for_package12_error_mapper,
            request_options=request_options,
        )

    def list_domains_for_package2(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainsForPackageResponse, ListDomainsForPackage2ErrorBody]:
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
            error_mapper=list_domains_for_package2_error_mapper,
            request_options=request_options,
        )

    def list_packages_for_domain12(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListPackagesForDomainResponse, ListPackagesForDomain12ErrorBody]:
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
            error_mapper=list_packages_for_domain12_error_mapper,
            request_options=request_options,
        )

    def list_packages_for_domain2(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackagesForDomainResponse, ListPackagesForDomain2ErrorBody]:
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
            error_mapper=list_packages_for_domain2_error_mapper,
            request_options=request_options,
        )

    def update_package(
        self,
        *,
        body: PackagesUpdate202111Request | PackagesUpdate202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageResponse, UpdatePackageErrorBody]:
        """Updates a package for use with Amazon OpenSearch Service domains. For more information, see Custom packages
        for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/packages/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesUpdate202111Request | PackagesUpdate202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePackageResponse],
            error_mapper=update_package_error_mapper,
            request_options=request_options,
        )

    def update_package1(
        self,
        *,
        body: PackagesUpdate201511Request | PackagesUpdate201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageResponse, UpdatePackage1ErrorBody]:
        """Updates a package for use with Amazon ES domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/packages/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesUpdate201511Request | PackagesUpdate201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePackageResponse],
            error_mapper=update_package1_error_mapper,
            request_options=request_options,
        )

    def update_package_scope(
        self,
        *,
        body: PackagesUpdateScope202111Request | PackagesUpdateScope202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageScopeResponse, UpdatePackageScopeErrorBody]:
        """Updates the scope of a package. Scope of the package defines users who can view and associate a package.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/updateScope"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesUpdateScope202111Request | PackagesUpdateScope202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePackageScopeResponse],
            error_mapper=update_package_scope_error_mapper,
            request_options=request_options,
        )


class AsyncPackagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_package(
        self,
        package_id: str,
        domain_name: str,
        *,
        body: PackagesAssociate202111Request | PackagesAssociate202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociatePackageResponse, AssociatePackageErrorBody]:
        """Associates a package with an Amazon OpenSearch Service domain. For more information, see Custom packages for
        Amazon OpenSearch Service.

        Args:
            package_id: Internal ID of the package to associate with a domain. Use DescribePackages to find this value.
            domain_name: Name of the domain to associate the package with.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/associate/{PackageID}/{DomainName}"
            ),
            path_params=[param[str]("PackageID", package_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesAssociate202111Request | PackagesAssociate202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociatePackageResponse],
            error_mapper=associate_package_error_mapper,
            request_options=request_options,
        )

    async def associate_package_amazon_open_search_service_packages_api(
        self, package_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AssociatePackageResponse, AssociatePackageAmazonOpenSearchServicePackagesApiErrorBody]:
        """Associates a package with an Amazon ES domain.

        Args:
            package_id: Internal ID of the package that you want to associate with a domain. Use DescribePackages to
                find this value.
            domain_name: Name of the domain that you want to associate the package with.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/associate/{PackageID}/{DomainName}"
            ),
            path_params=[param[str]("PackageID", package_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociatePackageResponse],
            error_mapper=associate_package_amazon_open_search_service_packages_api_error_mapper,
            request_options=request_options,
        )

    async def associate_packages(
        self,
        *,
        body: PackagesAssociateMultiple202111Request | PackagesAssociateMultiple202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociatePackagesResponse, AssociatePackagesErrorBody]:
        """Operation in the Amazon OpenSearch Service API for associating multiple packages with a domain
        simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/associateMultiple"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesAssociateMultiple202111Request | PackagesAssociateMultiple202111RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociatePackagesResponse],
            error_mapper=associate_packages_error_mapper,
            request_options=request_options,
        )

    async def create_package(
        self,
        *,
        body: Packages202111Request | Packages202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePackageResponse, CreatePackageErrorBody]:
        """Creates a package for use with Amazon OpenSearch Service domains. For more information, see Custom packages
        for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/packages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Packages202111Request | Packages202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePackageResponse],
            error_mapper=create_package_error_mapper,
            request_options=request_options,
        )

    async def create_package1(
        self,
        *,
        body: Packages201511Request | Packages201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePackageResponse, CreatePackage1ErrorBody]:
        """Create a package for use with Amazon ES domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/packages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Packages201511Request | Packages201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePackageResponse],
            error_mapper=create_package1_error_mapper,
            request_options=request_options,
        )

    async def delete_package(
        self, package_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePackageResponse, DeletePackageErrorBody]:
        """Deletes an Amazon OpenSearch Service package. For more information, see Custom packages for Amazon OpenSearch
        Service.

        Args:
            package_id: The internal ID of the package you want to delete. Use DescribePackages to find this value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/{PackageID}"
            ),
            path_params=[param[str]("PackageID", package_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePackageResponse],
            error_mapper=delete_package_error_mapper,
            request_options=request_options,
        )

    async def delete_package1(
        self, package_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePackageResponse, DeletePackage1ErrorBody]:
        """Delete the package.

        Args:
            package_id: Internal ID of the package that you want to delete. Use DescribePackages to find this value.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/{PackageID}"
            ),
            path_params=[param[str]("PackageID", package_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePackageResponse],
            error_mapper=delete_package1_error_mapper,
            request_options=request_options,
        )

    async def describe_packages(
        self,
        *,
        body: PackagesDescribe202111Request | PackagesDescribe202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribePackagesResponse, DescribePackagesErrorBody]:
        """Describes all packages available to OpenSearch Service. For more information, see Custom packages for Amazon
        OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/describe"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesDescribe202111Request | PackagesDescribe202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePackagesResponse],
            error_mapper=describe_packages_error_mapper,
            request_options=request_options,
        )

    async def describe_packages1(
        self,
        *,
        body: PackagesDescribe201511Request | PackagesDescribe201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsDescribePackagesResponse, DescribePackages1ErrorBody]:
        """Describes all packages available to Amazon ES. Includes options for filtering, limiting the number of
        results, and pagination.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/describe"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesDescribe201511Request | PackagesDescribe201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsDescribePackagesResponse],
            error_mapper=describe_packages1_error_mapper,
            request_options=request_options,
        )

    async def dissociate_package(
        self, package_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DissociatePackageResponse, DissociatePackageErrorBody]:
        """Removes a package from the specified Amazon OpenSearch Service domain. The package can't be in use with any
        OpenSearch index for the dissociation to succeed. The package is still available in OpenSearch Service for
        association later. For more information, see Custom packages for Amazon OpenSearch Service.

        Args:
            package_id: Internal ID of the package to dissociate from the domain. Use ListPackagesForDomain to find this
                value.
            domain_name: Name of the domain to dissociate the package from.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/dissociate/{PackageID}/{DomainName}"
            ),
            path_params=[param[str]("PackageID", package_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DissociatePackageResponse],
            error_mapper=dissociate_package_error_mapper,
            request_options=request_options,
        )

    async def dissociate_package1(
        self, package_id: str, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DissociatePackageResponse, DissociatePackage1ErrorBody]:
        """Dissociates a package from the Amazon ES domain.

        Args:
            package_id: Internal ID of the package that you want to associate with a domain. Use DescribePackages to
                find this value.
            domain_name: Name of the domain that you want to associate the package with.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/dissociate/{PackageID}/{DomainName}"
            ),
            path_params=[param[str]("PackageID", package_id), param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DissociatePackageResponse],
            error_mapper=dissociate_package1_error_mapper,
            request_options=request_options,
        )

    async def dissociate_packages(
        self,
        *,
        body: PackagesDissociateMultiple202111Request | PackagesDissociateMultiple202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DissociatePackagesResponse, DissociatePackagesErrorBody]:
        """Dissociates multiple packages from a domain simultaneously.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/dissociateMultiple"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                PackagesDissociateMultiple202111Request | PackagesDissociateMultiple202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DissociatePackagesResponse],
            error_mapper=dissociate_packages_error_mapper,
            request_options=request_options,
        )

    async def get_package_version_history12(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsGetPackageVersionHistoryResponse, GetPackageVersionHistory12ErrorBody]:
        """Returns a list of versions of the package, along with their creation time and commit message.

        Args:
            package_id: Returns an audit history of versions of the package.
            max_results: Limits results to a maximum number of versions.
            next_token: Used for pagination. Only necessary if a previous API call includes a non-null NextToken value.
                If provided, returns results for the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/packages/{PackageID}/history"
            ),
            path_params=[param[str]("PackageID", package_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsGetPackageVersionHistoryResponse],
            error_mapper=get_package_version_history12_error_mapper,
            request_options=request_options,
        )

    async def get_package_version_history2(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPackageVersionHistoryResponse, GetPackageVersionHistory2ErrorBody]:
        """Returns a list of Amazon OpenSearch Service package versions, along with their creation time, commit message,
        and plugin properties (if the package is a zip plugin package). For more information, see Custom packages for
        Amazon OpenSearch Service.

        Args:
            package_id: The unique identifier of the package.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial GetPackageVersionHistory operation returns a nextToken, you can include the
                returned nextToken in subsequent GetPackageVersionHistory operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/{PackageID}/history"
            ),
            path_params=[param[str]("PackageID", package_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPackageVersionHistoryResponse],
            error_mapper=get_package_version_history2_error_mapper,
            request_options=request_options,
        )

    async def list_domains_for_package12(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListDomainsForPackageResponse, ListDomainsForPackage12ErrorBody]:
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
            error_mapper=list_domains_for_package12_error_mapper,
            request_options=request_options,
        )

    async def list_domains_for_package2(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainsForPackageResponse, ListDomainsForPackage2ErrorBody]:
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
            error_mapper=list_domains_for_package2_error_mapper,
            request_options=request_options,
        )

    async def list_packages_for_domain12(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListPackagesForDomainResponse, ListPackagesForDomain12ErrorBody]:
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
            error_mapper=list_packages_for_domain12_error_mapper,
            request_options=request_options,
        )

    async def list_packages_for_domain2(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPackagesForDomainResponse, ListPackagesForDomain2ErrorBody]:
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
            error_mapper=list_packages_for_domain2_error_mapper,
            request_options=request_options,
        )

    async def update_package(
        self,
        *,
        body: PackagesUpdate202111Request | PackagesUpdate202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageResponse, UpdatePackageErrorBody]:
        """Updates a package for use with Amazon OpenSearch Service domains. For more information, see Custom packages
        for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2021-01-01/packages/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesUpdate202111Request | PackagesUpdate202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePackageResponse],
            error_mapper=update_package_error_mapper,
            request_options=request_options,
        )

    async def update_package1(
        self,
        *,
        body: PackagesUpdate201511Request | PackagesUpdate201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageResponse, UpdatePackage1ErrorBody]:
        """Updates a package for use with Amazon ES domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/packages/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesUpdate201511Request | PackagesUpdate201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePackageResponse],
            error_mapper=update_package1_error_mapper,
            request_options=request_options,
        )

    async def update_package_scope(
        self,
        *,
        body: PackagesUpdateScope202111Request | PackagesUpdateScope202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePackageScopeResponse, UpdatePackageScopeErrorBody]:
        """Updates the scope of a package. Scope of the package defines users who can view and associate a package.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/packages/updateScope"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PackagesUpdateScope202111Request | PackagesUpdateScope202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePackageScopeResponse],
            error_mapper=update_package_scope_error_mapper,
            request_options=request_options,
        )
