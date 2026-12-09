from __future__ import annotations

from typing import Any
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
from ..errors.accept_inbound_cross_cluster_search_connection_error import (
    AcceptInboundCrossClusterSearchConnectionErrorBody,
    accept_inbound_cross_cluster_search_connection_error_mapper,
)
from ..errors.authorize_vpc_endpoint_access1_error import (
    AuthorizeVpcEndpointAccess1ErrorBody,
    authorize_vpc_endpoint_access1_error_mapper,
)
from ..errors.authorize_vpc_endpoint_access_error import (
    AuthorizeVpcEndpointAccessErrorBody,
    authorize_vpc_endpoint_access_error_mapper,
)
from ..errors.cancel_elasticsearch_service_software_update_error import (
    CancelElasticsearchServiceSoftwareUpdateErrorBody,
    cancel_elasticsearch_service_software_update_error_mapper,
)
from ..errors.create_elasticsearch_domain_error import (
    CreateElasticsearchDomainErrorBody,
    create_elasticsearch_domain_error_mapper,
)
from ..errors.create_outbound_cross_cluster_search_connection_error import (
    CreateOutboundCrossClusterSearchConnectionErrorBody,
    create_outbound_cross_cluster_search_connection_error_mapper,
)
from ..errors.create_vpc_endpoint_error import CreateVpcEndpointErrorBody, create_vpc_endpoint_error_mapper
from ..errors.delete_elasticsearch_domain_error import (
    DeleteElasticsearchDomainErrorBody,
    delete_elasticsearch_domain_error_mapper,
)
from ..errors.delete_elasticsearch_service_role_error import (
    DeleteElasticsearchServiceRoleErrorBody,
    delete_elasticsearch_service_role_error_mapper,
)
from ..errors.delete_inbound_cross_cluster_search_connection_error import (
    DeleteInboundCrossClusterSearchConnectionErrorBody,
    delete_inbound_cross_cluster_search_connection_error_mapper,
)
from ..errors.delete_outbound_cross_cluster_search_connection_error import (
    DeleteOutboundCrossClusterSearchConnectionErrorBody,
    delete_outbound_cross_cluster_search_connection_error_mapper,
)
from ..errors.delete_vpc_endpoint_error import DeleteVpcEndpointErrorBody, delete_vpc_endpoint_error_mapper
from ..errors.describe_domain_auto_tunes1_error import (
    DescribeDomainAutoTunes1ErrorBody,
    describe_domain_auto_tunes1_error_mapper,
)
from ..errors.describe_domain_auto_tunes_error import (
    DescribeDomainAutoTunesErrorBody,
    describe_domain_auto_tunes_error_mapper,
)
from ..errors.describe_domain_change_progress1_error import (
    DescribeDomainChangeProgress1ErrorBody,
    describe_domain_change_progress1_error_mapper,
)
from ..errors.describe_domain_change_progress_error import (
    DescribeDomainChangeProgressErrorBody,
    describe_domain_change_progress_error_mapper,
)
from ..errors.describe_elasticsearch_domain_config2_error import (
    DescribeElasticsearchDomainConfig2ErrorBody,
    describe_elasticsearch_domain_config2_error_mapper,
)
from ..errors.describe_elasticsearch_domain_error import (
    DescribeElasticsearchDomainErrorBody,
    describe_elasticsearch_domain_error_mapper,
)
from ..errors.describe_elasticsearch_domains_error import (
    DescribeElasticsearchDomainsErrorBody,
    describe_elasticsearch_domains_error_mapper,
)
from ..errors.describe_elasticsearch_instance_type_limits_error import (
    DescribeElasticsearchInstanceTypeLimitsErrorBody,
    describe_elasticsearch_instance_type_limits_error_mapper,
)
from ..errors.describe_inbound_cross_cluster_search_connections_error import (
    DescribeInboundCrossClusterSearchConnectionsErrorBody,
    describe_inbound_cross_cluster_search_connections_error_mapper,
)
from ..errors.describe_outbound_cross_cluster_search_connections_error import (
    DescribeOutboundCrossClusterSearchConnectionsErrorBody,
    describe_outbound_cross_cluster_search_connections_error_mapper,
)
from ..errors.describe_reserved_elasticsearch_instance_offerings_error import (
    DescribeReservedElasticsearchInstanceOfferingsErrorBody,
    describe_reserved_elasticsearch_instance_offerings_error_mapper,
)
from ..errors.describe_reserved_elasticsearch_instances_error import (
    DescribeReservedElasticsearchInstancesErrorBody,
    describe_reserved_elasticsearch_instances_error_mapper,
)
from ..errors.describe_vpc_endpoints_error import DescribeVpcEndpointsErrorBody, describe_vpc_endpoints_error_mapper
from ..errors.get_compatible_elasticsearch_versions_error import (
    GetCompatibleElasticsearchVersionsErrorBody,
    get_compatible_elasticsearch_versions_error_mapper,
)
from ..errors.get_upgrade_history1_error import GetUpgradeHistory1ErrorBody, get_upgrade_history1_error_mapper
from ..errors.get_upgrade_history_error import GetUpgradeHistoryErrorBody, get_upgrade_history_error_mapper
from ..errors.get_upgrade_status1_error import GetUpgradeStatus1ErrorBody, get_upgrade_status1_error_mapper
from ..errors.get_upgrade_status_error import GetUpgradeStatusErrorBody, get_upgrade_status_error_mapper
from ..errors.list_elasticsearch_instance_types_error import (
    ListElasticsearchInstanceTypesErrorBody,
    list_elasticsearch_instance_types_error_mapper,
)
from ..errors.list_elasticsearch_versions_error import (
    ListElasticsearchVersionsErrorBody,
    list_elasticsearch_versions_error_mapper,
)
from ..errors.list_vpc_endpoint_access1_error import (
    ListVpcEndpointAccess1ErrorBody,
    list_vpc_endpoint_access1_error_mapper,
)
from ..errors.list_vpc_endpoint_access_error import (
    ListVpcEndpointAccessErrorBody,
    list_vpc_endpoint_access_error_mapper,
)
from ..errors.list_vpc_endpoints_error import ListVpcEndpointsErrorBody, list_vpc_endpoints_error_mapper
from ..errors.list_vpc_endpoints_for_domain1_error import (
    ListVpcEndpointsForDomain1ErrorBody,
    list_vpc_endpoints_for_domain1_error_mapper,
)
from ..errors.list_vpc_endpoints_for_domain_error import (
    ListVpcEndpointsForDomainErrorBody,
    list_vpc_endpoints_for_domain_error_mapper,
)
from ..errors.purchase_reserved_elasticsearch_instance_offering_error import (
    PurchaseReservedElasticsearchInstanceOfferingErrorBody,
    purchase_reserved_elasticsearch_instance_offering_error_mapper,
)
from ..errors.reject_inbound_cross_cluster_search_connection_error import (
    RejectInboundCrossClusterSearchConnectionErrorBody,
    reject_inbound_cross_cluster_search_connection_error_mapper,
)
from ..errors.revoke_vpc_endpoint_access1_error import (
    RevokeVpcEndpointAccess1ErrorBody,
    revoke_vpc_endpoint_access1_error_mapper,
)
from ..errors.revoke_vpc_endpoint_access_error import (
    RevokeVpcEndpointAccessErrorBody,
    revoke_vpc_endpoint_access_error_mapper,
)
from ..errors.start_elasticsearch_service_software_update_error import (
    StartElasticsearchServiceSoftwareUpdateErrorBody,
    start_elasticsearch_service_software_update_error_mapper,
)
from ..errors.update_elasticsearch_domain_config2_error import (
    UpdateElasticsearchDomainConfig2ErrorBody,
    update_elasticsearch_domain_config2_error_mapper,
)
from ..errors.update_vpc_endpoint_error import UpdateVpcEndpointErrorBody, update_vpc_endpoint_error_mapper
from ..errors.upgrade_elasticsearch_domain_error import (
    UpgradeElasticsearchDomainErrorBody,
    upgrade_elasticsearch_domain_error_mapper,
)
from ..models.accept_inbound_cross_cluster_search_connection_response import (
    AcceptInboundCrossClusterSearchConnectionResponse,
)
from ..models.authorize_vpc_endpoint_access_response import AuthorizeVpcEndpointAccessResponse
from ..models.cancel_elasticsearch_service_software_update_response import (
    CancelElasticsearchServiceSoftwareUpdateResponse,
)
from ..models.create_elasticsearch_domain_response import CreateElasticsearchDomainResponse
from ..models.create_outbound_cross_cluster_search_connection_response import (
    CreateOutboundCrossClusterSearchConnectionResponse,
)
from ..models.create_vpc_endpoint_response import CreateVpcEndpointResponse
from ..models.delete_elasticsearch_domain_response import DeleteElasticsearchDomainResponse
from ..models.delete_inbound_cross_cluster_search_connection_response import (
    DeleteInboundCrossClusterSearchConnectionResponse,
)
from ..models.delete_outbound_cross_cluster_search_connection_response import (
    DeleteOutboundCrossClusterSearchConnectionResponse,
)
from ..models.delete_vpc_endpoint_response import DeleteVpcEndpointResponse
from ..models.describe_domain_auto_tunes_response import DescribeDomainAutoTunesResponse
from ..models.describe_domain_change_progress_response import DescribeDomainChangeProgressResponse
from ..models.describe_elasticsearch_domain_config_response import DescribeElasticsearchDomainConfigResponse
from ..models.describe_elasticsearch_domain_response import DescribeElasticsearchDomainResponse
from ..models.describe_elasticsearch_domains_response import DescribeElasticsearchDomainsResponse
from ..models.describe_elasticsearch_instance_type_limits_response import (
    DescribeElasticsearchInstanceTypeLimitsResponse,
)
from ..models.describe_inbound_cross_cluster_search_connections_response import (
    DescribeInboundCrossClusterSearchConnectionsResponse,
)
from ..models.describe_outbound_cross_cluster_search_connections_response import (
    DescribeOutboundCrossClusterSearchConnectionsResponse,
)
from ..models.describe_reserved_elasticsearch_instance_offerings_response import (
    DescribeReservedElasticsearchInstanceOfferingsResponse,
)
from ..models.describe_reserved_elasticsearch_instances_response import DescribeReservedElasticsearchInstancesResponse
from ..models.describe_vpc_endpoints_response import DescribeVpcEndpointsResponse
from ..models.enums.instance_type_describe_elasticsearch_instance_type_limits import (
    InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr,
)
from ..models.es_ccs_inbound_connection_search201511_request import (
    EsCcsInboundConnectionSearch201511Request,
    EsCcsInboundConnectionSearch201511RequestDict,
)
from ..models.es_ccs_outbound_connection201511_request import (
    EsCcsOutboundConnection201511Request,
    EsCcsOutboundConnection201511RequestDict,
)
from ..models.es_ccs_outbound_connection_search201511_request import (
    EsCcsOutboundConnectionSearch201511Request,
    EsCcsOutboundConnectionSearch201511RequestDict,
)
from ..models.es_describe_domain_auto_tunes_response import EsDescribeDomainAutoTunesResponse
from ..models.es_domain201511_request import EsDomain201511Request, EsDomain201511RequestDict
from ..models.es_domain_authorize_vpc_endpoint_access201511_request import (
    EsDomainAuthorizeVpcEndpointAccess201511Request,
    EsDomainAuthorizeVpcEndpointAccess201511RequestDict,
)
from ..models.es_domain_config201511_request_amazon_open_search_service_es_api import (
    EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi,
    EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict,
)
from ..models.es_domain_info201511_request import EsDomainInfo201511Request, EsDomainInfo201511RequestDict
from ..models.es_domain_revoke_vpc_endpoint_access201511_request import (
    EsDomainRevokeVpcEndpointAccess201511Request,
    EsDomainRevokeVpcEndpointAccess201511RequestDict,
)
from ..models.es_get_upgrade_history_response import EsGetUpgradeHistoryResponse
from ..models.es_get_upgrade_status_response import EsGetUpgradeStatusResponse
from ..models.es_list_vpc_endpoint_access_response import EsListVpcEndpointAccessResponse
from ..models.es_list_vpc_endpoints_for_domain_response import EsListVpcEndpointsForDomainResponse
from ..models.es_list_vpc_endpoints_response import EsListVpcEndpointsResponse
from ..models.es_purchase_reserved_instance_offering201511_request import (
    EsPurchaseReservedInstanceOffering201511Request,
    EsPurchaseReservedInstanceOffering201511RequestDict,
)
from ..models.es_service_software_update_cancel201511_request import (
    EsServiceSoftwareUpdateCancel201511Request,
    EsServiceSoftwareUpdateCancel201511RequestDict,
)
from ..models.es_service_software_update_start201511_request import (
    EsServiceSoftwareUpdateStart201511Request,
    EsServiceSoftwareUpdateStart201511RequestDict,
)
from ..models.es_upgrade_domain201511_request import EsUpgradeDomain201511Request, EsUpgradeDomain201511RequestDict
from ..models.es_vpc_endpoints201511_request import EsVpcEndpoints201511Request, EsVpcEndpoints201511RequestDict
from ..models.es_vpc_endpoints_describe201511_request import (
    EsVpcEndpointsDescribe201511Request,
    EsVpcEndpointsDescribe201511RequestDict,
)
from ..models.es_vpc_endpoints_update201511_request import (
    EsVpcEndpointsUpdate201511Request,
    EsVpcEndpointsUpdate201511RequestDict,
)
from ..models.get_compatible_elasticsearch_versions_response import GetCompatibleElasticsearchVersionsResponse
from ..models.get_upgrade_history_response import GetUpgradeHistoryResponse
from ..models.get_upgrade_status_response import GetUpgradeStatusResponse
from ..models.list_elasticsearch_instance_types_response import ListElasticsearchInstanceTypesResponse
from ..models.list_elasticsearch_versions_response import ListElasticsearchVersionsResponse
from ..models.list_vpc_endpoint_access_response import ListVpcEndpointAccessResponse
from ..models.list_vpc_endpoints_for_domain_response import ListVpcEndpointsForDomainResponse
from ..models.opensearch_domain_authorize_vpc_endpoint_access202111_request import (
    OpensearchDomainAuthorizeVpcEndpointAccess202111Request,
    OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict,
)
from ..models.opensearch_domain_revoke_vpc_endpoint_access202111_request import (
    OpensearchDomainRevokeVpcEndpointAccess202111Request,
    OpensearchDomainRevokeVpcEndpointAccess202111RequestDict,
)
from ..models.purchase_reserved_elasticsearch_instance_offering_response import (
    PurchaseReservedElasticsearchInstanceOfferingResponse,
)
from ..models.reject_inbound_cross_cluster_search_connection_response import (
    RejectInboundCrossClusterSearchConnectionResponse,
)
from ..models.start_elasticsearch_service_software_update_response import (
    StartElasticsearchServiceSoftwareUpdateResponse,
)
from ..models.update_elasticsearch_domain_config_response import UpdateElasticsearchDomainConfigResponse
from ..models.update_vpc_endpoint_response import UpdateVpcEndpointResponse
from ..models.upgrade_elasticsearch_domain_response import UpgradeElasticsearchDomainResponse
from ..server.server import Server


class Es:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EsWithRawResponse(client, server, auth)

    def accept_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AcceptInboundCrossClusterSearchConnectionResponse:
        """Allows the destination domain owner to accept an inbound cross-cluster search connection request.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; LimitExceededException; ResourceNotFoundException ``error`` is
                ``DisabledOperationException | RawError``."""
        return unwrap(
            self._with_raw_response.accept_inbound_cross_cluster_search_connection(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    def authorize_vpc_endpoint_access(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainAuthorizeVpcEndpointAccess202111Request
            | OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorizeVpcEndpointAccessResponse:
        """Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to provide access to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.authorize_vpc_endpoint_access(
                domain_name, body=body, request_options=request_options
            ),
        )

    def authorize_vpc_endpoint_access1(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainAuthorizeVpcEndpointAccess201511Request | EsDomainAuthorizeVpcEndpointAccess201511RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AuthorizeVpcEndpointAccessResponse:
        """Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to provide access to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.authorize_vpc_endpoint_access1(
                domain_name, body=body, request_options=request_options
            ),
        )

    def cancel_elasticsearch_service_software_update(
        self,
        *,
        body: EsServiceSoftwareUpdateCancel201511Request | EsServiceSoftwareUpdateCancel201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelElasticsearchServiceSoftwareUpdateResponse:
        """Cancels a scheduled service software update for an Amazon ES domain. You can only perform this operation
        before the AutomatedUpdateDate and when the UpdateStatus is in the PENDING_UPDATE state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_elasticsearch_service_software_update(
                body=body, request_options=request_options
            ),
        )

    def create_elasticsearch_domain(
        self,
        *,
        body: EsDomain201511Request | EsDomain201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateElasticsearchDomainResponse:
        """Creates a new Elasticsearch domain. For more information, see Creating Elasticsearch Domains in the Amazon
        Elasticsearch Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; InvalidTypeException;
                LimitExceededException; ResourceAlreadyExistsException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.create_elasticsearch_domain(body=body, request_options=request_options))

    def create_outbound_cross_cluster_search_connection(
        self,
        *,
        body: EsCcsOutboundConnection201511Request | EsCcsOutboundConnection201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateOutboundCrossClusterSearchConnectionResponse:
        """Creates a new cross-cluster search connection from a source domain to a destination domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; LimitExceededException; ResourceAlreadyExistsException
                InternalException ``error`` is ``DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.create_outbound_cross_cluster_search_connection(
                body=body, request_options=request_options
            ),
        )

    def create_vpc_endpoint(
        self,
        *,
        body: EsVpcEndpoints201511Request | EsVpcEndpoints201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateVpcEndpointResponse:
        """Creates an Amazon OpenSearch Service-managed VPC endpoint.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ConflictException; DisabledOperationException;
                LimitExceededException InternalException ``error`` is ``BaseExceptionModel | ConflictException |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.create_vpc_endpoint(body=body, request_options=request_options))

    def delete_elasticsearch_domain(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteElasticsearchDomainResponse:
        """Permanently deletes the specified Elasticsearch domain and all of its data. Once a domain is deleted, it
        cannot be recovered.

        Args:
            domain_name: The name of the Elasticsearch domain that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_elasticsearch_domain(domain_name, request_options=request_options))

    def delete_elasticsearch_service_role(self, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes the service-linked role that Elasticsearch Service uses to manage and maintain VPC domains. Role
        deletion will fail if any existing VPC domains use the role. You must delete any such Elasticsearch domains
        before deleting the role. See Deleting Elasticsearch Service Role in VPC Endpoints for Amazon Elasticsearch
        Service Domains.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ``error`` is ``BaseExceptionModel |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_elasticsearch_service_role(request_options=request_options))

    def delete_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteInboundCrossClusterSearchConnectionResponse:
        """Allows the destination domain owner to delete an existing inbound cross-cluster search connection.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_inbound_cross_cluster_search_connection(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    def delete_outbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteOutboundCrossClusterSearchConnectionResponse:
        """Allows the source domain owner to delete an existing outbound cross-cluster search connection.

        Args:
            cross_cluster_search_connection_id: The id of the outbound connection that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_outbound_cross_cluster_search_connection(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    def delete_vpc_endpoint(
        self, vpc_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteVpcEndpointResponse:
        """Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.

        Args:
            vpc_endpoint_id: The unique identifier of the endpoint to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_vpc_endpoint(vpc_endpoint_id, request_options=request_options))

    def describe_domain_auto_tunes(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDomainAutoTunesResponse:
        """Returns the list of optimizations that Auto-Tune has made to an Amazon OpenSearch Service domain. For more
        information, see Auto-Tune for Amazon OpenSearch Service.

        Args:
            domain_name: Name of the domain that you want Auto-Tune details about.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeDomainAutoTunes operation returns a nextToken, you can include the
                returned nextToken in subsequent DescribeDomainAutoTunes operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_domain_auto_tunes(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def describe_domain_auto_tunes1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EsDescribeDomainAutoTunesResponse:
        """Provides scheduled Auto-Tune action details for the Elasticsearch domain, such as Auto-Tune action type,
        description, severity, and scheduled date.

        Args:
            domain_name: Specifies the domain name for which you want Auto-Tune action details.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken is sent in case the earlier API call results contain the NextToken. It is used for
                pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_domain_auto_tunes1(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def describe_domain_change_progress(
        self, domain_name: str, *, changeid: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDomainChangeProgressResponse:
        """Returns information about the current blue/green deployment happening on an Amazon OpenSearch Service domain.
        For more information, see Making configuration changes in Amazon OpenSearch Service.

        Args:
            domain_name: The name of the domain to get progress information for.
            changeid: The specific change ID for which you want to get progress information. If omitted, the request
                returns information about the most recent configuration change.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_domain_change_progress(
                domain_name, changeid=changeid, request_options=request_options
            ),
        )

    def describe_domain_change_progress1(
        self, domain_name: str, *, changeid: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDomainChangeProgressResponse:
        """Returns information about the current blue/green deployment happening on a domain, including a change ID,
        status, and progress stages.

        Args:
            domain_name: The domain you want to get the progress information about.
            changeid: The specific change ID for which you want to get progress information. This is an optional
                parameter. If omitted, the service returns information about the most recent configuration change.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_domain_change_progress1(
                domain_name, changeid=changeid, request_options=request_options
            ),
        )

    def describe_elasticsearch_domain(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeElasticsearchDomainResponse:
        """Returns domain configuration information about the specified Elasticsearch domain, including the domain ID,
        domain endpoint, and domain ARN.

        Args:
            domain_name: The name of the Elasticsearch domain for which you want information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_elasticsearch_domain(domain_name, request_options=request_options)
        )

    def describe_elasticsearch_domain_config2(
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
            self._with_raw_response.describe_elasticsearch_domain_config2(domain_name, request_options=request_options)
        )

    def describe_elasticsearch_domains(
        self,
        *,
        body: EsDomainInfo201511Request | EsDomainInfo201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeElasticsearchDomainsResponse:
        """Returns domain configuration information about the specified Elasticsearch domains, including the domain ID,
        domain endpoint, and domain ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ``error`` is ``BaseExceptionModel |
                InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_elasticsearch_domains(body=body, request_options=request_options)
        )

    def describe_elasticsearch_instance_type_limits(
        self,
        instance_type: InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr,
        elasticsearch_version: str,
        *,
        domain_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeElasticsearchInstanceTypeLimitsResponse:
        """Describe Elasticsearch Limits for a given InstanceType and ElasticsearchVersion. When modifying existing
        Domain, specify the DomainName to know what Limits are supported for modifying.

        Args:
            instance_type: The instance type for an Elasticsearch cluster for which Elasticsearch Limits are needed.
            elasticsearch_version: Version of Elasticsearch for which Limits are needed.
            domain_name: DomainName represents the name of the Domain that we are trying to modify. This should be
                present only if we are querying for Elasticsearch Limits for existing domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | InvalidTypeException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_elasticsearch_instance_type_limits(
                instance_type, elasticsearch_version, domain_name=domain_name, request_options=request_options
            ),
        )

    def describe_inbound_cross_cluster_search_connections(
        self,
        *,
        body: EsCcsInboundConnectionSearch201511Request | EsCcsInboundConnectionSearch201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeInboundCrossClusterSearchConnectionsResponse:
        """Lists all the inbound cross-cluster search connections for a destination domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException InvalidPaginationTokenException ``error`` is
                ``InvalidPaginationTokenException | DisabledOperationException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_inbound_cross_cluster_search_connections(
                body=body, request_options=request_options
            ),
        )

    def describe_outbound_cross_cluster_search_connections(
        self,
        *,
        body: EsCcsOutboundConnectionSearch201511Request | EsCcsOutboundConnectionSearch201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeOutboundCrossClusterSearchConnectionsResponse:
        """Lists all the outbound cross-cluster search connections for a source domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException InvalidPaginationTokenException ``error`` is
                ``InvalidPaginationTokenException | DisabledOperationException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_outbound_cross_cluster_search_connections(
                body=body, request_options=request_options
            ),
        )

    def describe_reserved_elasticsearch_instance_offerings(
        self,
        *,
        offering_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeReservedElasticsearchInstanceOfferingsResponse:
        """Lists available reserved Elasticsearch instance offerings.

        Args:
            offering_id: The offering identifier filter value. Use this parameter to show only the available offering
                that matches the specified reservation identifier.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_reserved_elasticsearch_instance_offerings(
                offering_id=offering_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def describe_reserved_elasticsearch_instances(
        self,
        *,
        reservation_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeReservedElasticsearchInstancesResponse:
        """Returns information about reserved Elasticsearch instances for this account.

        Args:
            reservation_id: The reserved instance identifier filter value. Use this parameter to show only the
                reservation that matches the specified reserved Elasticsearch instance ID.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_reserved_elasticsearch_instances(
                reservation_id=reservation_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def describe_vpc_endpoints(
        self,
        *,
        body: EsVpcEndpointsDescribe201511Request | EsVpcEndpointsDescribe201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeVpcEndpointsResponse:
        """Describes one or more Amazon OpenSearch Service-managed VPC endpoints.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.describe_vpc_endpoints(body=body, request_options=request_options))

    def get_compatible_elasticsearch_versions(
        self, *, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetCompatibleElasticsearchVersionsResponse:
        """Returns a list of upgrade compatible Elastisearch versions. You can optionally pass a DomainName to get all
        upgrade compatible Elasticsearch versions for that specific domain.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_compatible_elasticsearch_versions(
                domain_name=domain_name, request_options=request_options
            ),
        )

    def get_upgrade_history(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetUpgradeHistoryResponse:
        """Retrieves the complete history of the last 10 upgrades performed on an Amazon OpenSearch Service domain.

        Args:
            domain_name: The name of an existing domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial GetUpgradeHistory operation returns a nextToken, you can include the returned
                nextToken in subsequent GetUpgradeHistory operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_upgrade_history(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def get_upgrade_history1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EsGetUpgradeHistoryResponse:
        """Retrieves the complete history of the last 10 upgrades that were performed on the domain.

        Args:
            domain_name: Value sent with the request.
            max_results: Value sent with the request.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_upgrade_history1(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def get_upgrade_status(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetUpgradeStatusResponse:
        """Returns the most recent status of the last upgrade or upgrade eligibility check performed on an Amazon
        OpenSearch Service domain.

        Args:
            domain_name: The domain of the domain to get upgrade status information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(self._with_raw_response.get_upgrade_status(domain_name, request_options=request_options))

    def get_upgrade_status1(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> EsGetUpgradeStatusResponse:
        """Retrieves the latest status of the last upgrade or upgrade eligibility check that was performed on the
        domain.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(self._with_raw_response.get_upgrade_status1(domain_name, request_options=request_options))

    def list_elasticsearch_instance_types(
        self,
        elasticsearch_version: str,
        *,
        domain_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListElasticsearchInstanceTypesResponse:
        """List all Elasticsearch instance types that are supported for given ElasticsearchVersion

        Args:
            elasticsearch_version: Version of Elasticsearch for which list of supported elasticsearch instance types are
                needed.
            domain_name: DomainName represents the name of the Domain that we are trying to modify. This should be
                present only if we are querying for list of available Elasticsearch instance types when modifying
                existing domain.
            max_results: Set this value to limit the number of results returned. Value provided must be greater than 30
                else it wont be honored.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_elasticsearch_instance_types(
                elasticsearch_version,
                domain_name=domain_name,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_elasticsearch_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListElasticsearchVersionsResponse:
        """List all supported Elasticsearch versions

        Args:
            max_results: Set this value to limit the number of results returned. Value provided must be greater than 10
                else it wont be honored.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_elasticsearch_versions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_vpc_endpoint_access(
        self, domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ListVpcEndpointAccessResponse:
        """Retrieves information about each Amazon Web Services principal that is allowed to access a given Amazon
        OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to retrieve access information for.
            next_token: If your initial ListVpcEndpointAccess operation returns a nextToken, you can include the
                returned nextToken in subsequent ListVpcEndpointAccess operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_vpc_endpoint_access(
                domain_name, next_token=next_token, request_options=request_options
            ),
        )

    def list_vpc_endpoint_access1(
        self, domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> EsListVpcEndpointAccessResponse:
        """Retrieves information about each principal that is allowed to access a given Amazon OpenSearch Service domain
        through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to retrieve access information for.
            next_token: Provides an identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_vpc_endpoint_access1(
                domain_name, next_token=next_token, request_options=request_options
            ),
        )

    def list_vpc_endpoints(
        self, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> EsListVpcEndpointsResponse:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current account and Region.

        Args:
            next_token: Identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_vpc_endpoints(next_token=next_token, request_options=request_options)
        )

    def list_vpc_endpoints_for_domain(
        self, domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ListVpcEndpointsForDomainResponse:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.

        Args:
            domain_name: The name of the domain to list associated VPC endpoints for.
            next_token: If your initial ListEndpointsForDomain operation returns a nextToken, you can include the
                returned nextToken in subsequent ListEndpointsForDomain operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_vpc_endpoints_for_domain(
                domain_name, next_token=next_token, request_options=request_options
            ),
        )

    def list_vpc_endpoints_for_domain1(
        self, domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> EsListVpcEndpointsForDomainResponse:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.

        Args:
            domain_name: Name of the ElasticSearch domain whose VPC endpoints are to be listed.
            next_token: Provides an identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_vpc_endpoints_for_domain1(
                domain_name, next_token=next_token, request_options=request_options
            ),
        )

    def purchase_reserved_elasticsearch_instance_offering(
        self,
        *,
        body: (
            EsPurchaseReservedInstanceOffering201511Request | EsPurchaseReservedInstanceOffering201511RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PurchaseReservedElasticsearchInstanceOfferingResponse:
        """Allows you to purchase reserved Elasticsearch instances.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; LimitExceededException; ResourceAlreadyExistsException;
                ResourceNotFoundException InternalException ValidationException ``error`` is ``ValidationException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.purchase_reserved_elasticsearch_instance_offering(
                body=body, request_options=request_options
            ),
        )

    def reject_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> RejectInboundCrossClusterSearchConnectionResponse:
        """Allows the destination domain owner to reject an inbound cross-cluster search connection request.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to reject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(
            self._with_raw_response.reject_inbound_cross_cluster_search_connection(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    def revoke_vpc_endpoint_access(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainRevokeVpcEndpointAccess202111Request
            | OpensearchDomainRevokeVpcEndpointAccess202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain.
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
            self._with_raw_response.revoke_vpc_endpoint_access(domain_name, body=body, request_options=request_options)
        )

    def revoke_vpc_endpoint_access1(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainRevokeVpcEndpointAccess201511Request | EsDomainRevokeVpcEndpointAccess201511RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain.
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
            self._with_raw_response.revoke_vpc_endpoint_access1(domain_name, body=body, request_options=request_options)
        )

    def start_elasticsearch_service_software_update(
        self,
        *,
        body: EsServiceSoftwareUpdateStart201511Request | EsServiceSoftwareUpdateStart201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartElasticsearchServiceSoftwareUpdateResponse:
        """Schedules a service software update for an Amazon ES domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.start_elasticsearch_service_software_update(
                body=body, request_options=request_options
            ),
        )

    def update_elasticsearch_domain_config2(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi
            | EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict
            | None
        ) = None,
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
            self._with_raw_response.update_elasticsearch_domain_config2(
                domain_name, body=body, request_options=request_options
            ),
        )

    def update_vpc_endpoint(
        self,
        *,
        body: EsVpcEndpointsUpdate201511Request | EsVpcEndpointsUpdate201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateVpcEndpointResponse:
        """Modifies an Amazon OpenSearch Service-managed interface VPC endpoint.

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
        return unwrap(self._with_raw_response.update_vpc_endpoint(body=body, request_options=request_options))

    def upgrade_elasticsearch_domain(
        self,
        *,
        body: EsUpgradeDomain201511Request | EsUpgradeDomain201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpgradeElasticsearchDomainResponse:
        """Allows you to either upgrade your domain or perform an Upgrade eligibility check to a compatible
        Elasticsearch version.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceAlreadyExistsException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.upgrade_elasticsearch_domain(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> EsWithRawResponse:
        return self._with_raw_response


class AsyncEs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEsWithRawResponse(client, server, auth)

    async def accept_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AcceptInboundCrossClusterSearchConnectionResponse:
        """Allows the destination domain owner to accept an inbound cross-cluster search connection request.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; LimitExceededException; ResourceNotFoundException ``error`` is
                ``DisabledOperationException | RawError``."""
        return unwrap(
            await self._with_raw_response.accept_inbound_cross_cluster_search_connection(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    async def authorize_vpc_endpoint_access(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainAuthorizeVpcEndpointAccess202111Request
            | OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorizeVpcEndpointAccessResponse:
        """Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to provide access to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.authorize_vpc_endpoint_access(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def authorize_vpc_endpoint_access1(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainAuthorizeVpcEndpointAccess201511Request | EsDomainAuthorizeVpcEndpointAccess201511RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AuthorizeVpcEndpointAccessResponse:
        """Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to provide access to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.authorize_vpc_endpoint_access1(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def cancel_elasticsearch_service_software_update(
        self,
        *,
        body: EsServiceSoftwareUpdateCancel201511Request | EsServiceSoftwareUpdateCancel201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelElasticsearchServiceSoftwareUpdateResponse:
        """Cancels a scheduled service software update for an Amazon ES domain. You can only perform this operation
        before the AutomatedUpdateDate and when the UpdateStatus is in the PENDING_UPDATE state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_elasticsearch_service_software_update(
                body=body, request_options=request_options
            ),
        )

    async def create_elasticsearch_domain(
        self,
        *,
        body: EsDomain201511Request | EsDomain201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateElasticsearchDomainResponse:
        """Creates a new Elasticsearch domain. For more information, see Creating Elasticsearch Domains in the Amazon
        Elasticsearch Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; InvalidTypeException;
                LimitExceededException; ResourceAlreadyExistsException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_elasticsearch_domain(body=body, request_options=request_options)
        )

    async def create_outbound_cross_cluster_search_connection(
        self,
        *,
        body: EsCcsOutboundConnection201511Request | EsCcsOutboundConnection201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateOutboundCrossClusterSearchConnectionResponse:
        """Creates a new cross-cluster search connection from a source domain to a destination domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; LimitExceededException; ResourceAlreadyExistsException
                InternalException ``error`` is ``DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_outbound_cross_cluster_search_connection(
                body=body, request_options=request_options
            ),
        )

    async def create_vpc_endpoint(
        self,
        *,
        body: EsVpcEndpoints201511Request | EsVpcEndpoints201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateVpcEndpointResponse:
        """Creates an Amazon OpenSearch Service-managed VPC endpoint.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ConflictException; DisabledOperationException;
                LimitExceededException InternalException ``error`` is ``BaseExceptionModel | ConflictException |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.create_vpc_endpoint(body=body, request_options=request_options))

    async def delete_elasticsearch_domain(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteElasticsearchDomainResponse:
        """Permanently deletes the specified Elasticsearch domain and all of its data. Once a domain is deleted, it
        cannot be recovered.

        Args:
            domain_name: The name of the Elasticsearch domain that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_elasticsearch_domain(domain_name, request_options=request_options)
        )

    async def delete_elasticsearch_service_role(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes the service-linked role that Elasticsearch Service uses to manage and maintain VPC domains. Role
        deletion will fail if any existing VPC domains use the role. You must delete any such Elasticsearch domains
        before deleting the role. See Deleting Elasticsearch Service Role in VPC Endpoints for Amazon Elasticsearch
        Service Domains.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ``error`` is ``BaseExceptionModel |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.delete_elasticsearch_service_role(request_options=request_options))

    async def delete_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteInboundCrossClusterSearchConnectionResponse:
        """Allows the destination domain owner to delete an existing inbound cross-cluster search connection.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_inbound_cross_cluster_search_connection(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    async def delete_outbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteOutboundCrossClusterSearchConnectionResponse:
        """Allows the source domain owner to delete an existing outbound cross-cluster search connection.

        Args:
            cross_cluster_search_connection_id: The id of the outbound connection that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_outbound_cross_cluster_search_connection(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    async def delete_vpc_endpoint(
        self, vpc_endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteVpcEndpointResponse:
        """Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.

        Args:
            vpc_endpoint_id: The unique identifier of the endpoint to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_vpc_endpoint(vpc_endpoint_id, request_options=request_options)
        )

    async def describe_domain_auto_tunes(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDomainAutoTunesResponse:
        """Returns the list of optimizations that Auto-Tune has made to an Amazon OpenSearch Service domain. For more
        information, see Auto-Tune for Amazon OpenSearch Service.

        Args:
            domain_name: Name of the domain that you want Auto-Tune details about.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeDomainAutoTunes operation returns a nextToken, you can include the
                returned nextToken in subsequent DescribeDomainAutoTunes operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_domain_auto_tunes(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def describe_domain_auto_tunes1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EsDescribeDomainAutoTunesResponse:
        """Provides scheduled Auto-Tune action details for the Elasticsearch domain, such as Auto-Tune action type,
        description, severity, and scheduled date.

        Args:
            domain_name: Specifies the domain name for which you want Auto-Tune action details.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken is sent in case the earlier API call results contain the NextToken. It is used for
                pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_domain_auto_tunes1(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def describe_domain_change_progress(
        self, domain_name: str, *, changeid: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDomainChangeProgressResponse:
        """Returns information about the current blue/green deployment happening on an Amazon OpenSearch Service domain.
        For more information, see Making configuration changes in Amazon OpenSearch Service.

        Args:
            domain_name: The name of the domain to get progress information for.
            changeid: The specific change ID for which you want to get progress information. If omitted, the request
                returns information about the most recent configuration change.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_domain_change_progress(
                domain_name, changeid=changeid, request_options=request_options
            ),
        )

    async def describe_domain_change_progress1(
        self, domain_name: str, *, changeid: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDomainChangeProgressResponse:
        """Returns information about the current blue/green deployment happening on a domain, including a change ID,
        status, and progress stages.

        Args:
            domain_name: The domain you want to get the progress information about.
            changeid: The specific change ID for which you want to get progress information. This is an optional
                parameter. If omitted, the service returns information about the most recent configuration change.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_domain_change_progress1(
                domain_name, changeid=changeid, request_options=request_options
            ),
        )

    async def describe_elasticsearch_domain(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeElasticsearchDomainResponse:
        """Returns domain configuration information about the specified Elasticsearch domain, including the domain ID,
        domain endpoint, and domain ARN.

        Args:
            domain_name: The name of the Elasticsearch domain for which you want information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_elasticsearch_domain(domain_name, request_options=request_options)
        )

    async def describe_elasticsearch_domain_config2(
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
            await self._with_raw_response.describe_elasticsearch_domain_config2(
                domain_name, request_options=request_options
            ),
        )

    async def describe_elasticsearch_domains(
        self,
        *,
        body: EsDomainInfo201511Request | EsDomainInfo201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeElasticsearchDomainsResponse:
        """Returns domain configuration information about the specified Elasticsearch domains, including the domain ID,
        domain endpoint, and domain ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ``error`` is ``BaseExceptionModel |
                InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_elasticsearch_domains(body=body, request_options=request_options)
        )

    async def describe_elasticsearch_instance_type_limits(
        self,
        instance_type: InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr,
        elasticsearch_version: str,
        *,
        domain_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeElasticsearchInstanceTypeLimitsResponse:
        """Describe Elasticsearch Limits for a given InstanceType and ElasticsearchVersion. When modifying existing
        Domain, specify the DomainName to know what Limits are supported for modifying.

        Args:
            instance_type: The instance type for an Elasticsearch cluster for which Elasticsearch Limits are needed.
            elasticsearch_version: Version of Elasticsearch for which Limits are needed.
            domain_name: DomainName represents the name of the Domain that we are trying to modify. This should be
                present only if we are querying for Elasticsearch Limits for existing domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | InvalidTypeException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_elasticsearch_instance_type_limits(
                instance_type, elasticsearch_version, domain_name=domain_name, request_options=request_options
            ),
        )

    async def describe_inbound_cross_cluster_search_connections(
        self,
        *,
        body: EsCcsInboundConnectionSearch201511Request | EsCcsInboundConnectionSearch201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeInboundCrossClusterSearchConnectionsResponse:
        """Lists all the inbound cross-cluster search connections for a destination domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException InvalidPaginationTokenException ``error`` is
                ``InvalidPaginationTokenException | DisabledOperationException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_inbound_cross_cluster_search_connections(
                body=body, request_options=request_options
            ),
        )

    async def describe_outbound_cross_cluster_search_connections(
        self,
        *,
        body: EsCcsOutboundConnectionSearch201511Request | EsCcsOutboundConnectionSearch201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeOutboundCrossClusterSearchConnectionsResponse:
        """Lists all the outbound cross-cluster search connections for a source domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException InvalidPaginationTokenException ``error`` is
                ``InvalidPaginationTokenException | DisabledOperationException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_outbound_cross_cluster_search_connections(
                body=body, request_options=request_options
            ),
        )

    async def describe_reserved_elasticsearch_instance_offerings(
        self,
        *,
        offering_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeReservedElasticsearchInstanceOfferingsResponse:
        """Lists available reserved Elasticsearch instance offerings.

        Args:
            offering_id: The offering identifier filter value. Use this parameter to show only the available offering
                that matches the specified reservation identifier.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_reserved_elasticsearch_instance_offerings(
                offering_id=offering_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def describe_reserved_elasticsearch_instances(
        self,
        *,
        reservation_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeReservedElasticsearchInstancesResponse:
        """Returns information about reserved Elasticsearch instances for this account.

        Args:
            reservation_id: The reserved instance identifier filter value. Use this parameter to show only the
                reservation that matches the specified reserved Elasticsearch instance ID.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_reserved_elasticsearch_instances(
                reservation_id=reservation_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def describe_vpc_endpoints(
        self,
        *,
        body: EsVpcEndpointsDescribe201511Request | EsVpcEndpointsDescribe201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeVpcEndpointsResponse:
        """Describes one or more Amazon OpenSearch Service-managed VPC endpoints.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.describe_vpc_endpoints(body=body, request_options=request_options))

    async def get_compatible_elasticsearch_versions(
        self, *, domain_name: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCompatibleElasticsearchVersionsResponse:
        """Returns a list of upgrade compatible Elastisearch versions. You can optionally pass a DomainName to get all
        upgrade compatible Elasticsearch versions for that specific domain.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_compatible_elasticsearch_versions(
                domain_name=domain_name, request_options=request_options
            ),
        )

    async def get_upgrade_history(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetUpgradeHistoryResponse:
        """Retrieves the complete history of the last 10 upgrades performed on an Amazon OpenSearch Service domain.

        Args:
            domain_name: The name of an existing domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial GetUpgradeHistory operation returns a nextToken, you can include the returned
                nextToken in subsequent GetUpgradeHistory operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_upgrade_history(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def get_upgrade_history1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EsGetUpgradeHistoryResponse:
        """Retrieves the complete history of the last 10 upgrades that were performed on the domain.

        Args:
            domain_name: Value sent with the request.
            max_results: Value sent with the request.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_upgrade_history1(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def get_upgrade_status(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetUpgradeStatusResponse:
        """Returns the most recent status of the last upgrade or upgrade eligibility check performed on an Amazon
        OpenSearch Service domain.

        Args:
            domain_name: The domain of the domain to get upgrade status information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_upgrade_status(domain_name, request_options=request_options))

    async def get_upgrade_status1(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EsGetUpgradeStatusResponse:
        """Retrieves the latest status of the last upgrade or upgrade eligibility check that was performed on the
        domain.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_upgrade_status1(domain_name, request_options=request_options))

    async def list_elasticsearch_instance_types(
        self,
        elasticsearch_version: str,
        *,
        domain_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListElasticsearchInstanceTypesResponse:
        """List all Elasticsearch instance types that are supported for given ElasticsearchVersion

        Args:
            elasticsearch_version: Version of Elasticsearch for which list of supported elasticsearch instance types are
                needed.
            domain_name: DomainName represents the name of the Domain that we are trying to modify. This should be
                present only if we are querying for list of available Elasticsearch instance types when modifying
                existing domain.
            max_results: Set this value to limit the number of results returned. Value provided must be greater than 30
                else it wont be honored.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_elasticsearch_instance_types(
                elasticsearch_version,
                domain_name=domain_name,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_elasticsearch_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListElasticsearchVersionsResponse:
        """List all supported Elasticsearch versions

        Args:
            max_results: Set this value to limit the number of results returned. Value provided must be greater than 10
                else it wont be honored.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_elasticsearch_versions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_vpc_endpoint_access(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListVpcEndpointAccessResponse:
        """Retrieves information about each Amazon Web Services principal that is allowed to access a given Amazon
        OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to retrieve access information for.
            next_token: If your initial ListVpcEndpointAccess operation returns a nextToken, you can include the
                returned nextToken in subsequent ListVpcEndpointAccess operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_vpc_endpoint_access(
                domain_name, next_token=next_token, request_options=request_options
            ),
        )

    async def list_vpc_endpoint_access1(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EsListVpcEndpointAccessResponse:
        """Retrieves information about each principal that is allowed to access a given Amazon OpenSearch Service domain
        through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to retrieve access information for.
            next_token: Provides an identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_vpc_endpoint_access1(
                domain_name, next_token=next_token, request_options=request_options
            ),
        )

    async def list_vpc_endpoints(
        self, *, next_token: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EsListVpcEndpointsResponse:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current account and Region.

        Args:
            next_token: Identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_vpc_endpoints(next_token=next_token, request_options=request_options)
        )

    async def list_vpc_endpoints_for_domain(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListVpcEndpointsForDomainResponse:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.

        Args:
            domain_name: The name of the domain to list associated VPC endpoints for.
            next_token: If your initial ListEndpointsForDomain operation returns a nextToken, you can include the
                returned nextToken in subsequent ListEndpointsForDomain operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_vpc_endpoints_for_domain(
                domain_name, next_token=next_token, request_options=request_options
            ),
        )

    async def list_vpc_endpoints_for_domain1(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EsListVpcEndpointsForDomainResponse:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.

        Args:
            domain_name: Name of the ElasticSearch domain whose VPC endpoints are to be listed.
            next_token: Provides an identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_vpc_endpoints_for_domain1(
                domain_name, next_token=next_token, request_options=request_options
            ),
        )

    async def purchase_reserved_elasticsearch_instance_offering(
        self,
        *,
        body: (
            EsPurchaseReservedInstanceOffering201511Request | EsPurchaseReservedInstanceOffering201511RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PurchaseReservedElasticsearchInstanceOfferingResponse:
        """Allows you to purchase reserved Elasticsearch instances.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; LimitExceededException; ResourceAlreadyExistsException;
                ResourceNotFoundException InternalException ValidationException ``error`` is ``ValidationException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.purchase_reserved_elasticsearch_instance_offering(
                body=body, request_options=request_options
            ),
        )

    async def reject_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RejectInboundCrossClusterSearchConnectionResponse:
        """Allows the destination domain owner to reject an inbound cross-cluster search connection request.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to reject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.reject_inbound_cross_cluster_search_connection(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    async def revoke_vpc_endpoint_access(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainRevokeVpcEndpointAccess202111Request
            | OpensearchDomainRevokeVpcEndpointAccess202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain.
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
            await self._with_raw_response.revoke_vpc_endpoint_access(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def revoke_vpc_endpoint_access1(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainRevokeVpcEndpointAccess201511Request | EsDomainRevokeVpcEndpointAccess201511RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain.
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
            await self._with_raw_response.revoke_vpc_endpoint_access1(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def start_elasticsearch_service_software_update(
        self,
        *,
        body: EsServiceSoftwareUpdateStart201511Request | EsServiceSoftwareUpdateStart201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartElasticsearchServiceSoftwareUpdateResponse:
        """Schedules a service software update for an Amazon ES domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_elasticsearch_service_software_update(
                body=body, request_options=request_options
            ),
        )

    async def update_elasticsearch_domain_config2(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi
            | EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict
            | None
        ) = None,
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
            await self._with_raw_response.update_elasticsearch_domain_config2(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def update_vpc_endpoint(
        self,
        *,
        body: EsVpcEndpointsUpdate201511Request | EsVpcEndpointsUpdate201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateVpcEndpointResponse:
        """Modifies an Amazon OpenSearch Service-managed interface VPC endpoint.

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
        return unwrap(await self._with_raw_response.update_vpc_endpoint(body=body, request_options=request_options))

    async def upgrade_elasticsearch_domain(
        self,
        *,
        body: EsUpgradeDomain201511Request | EsUpgradeDomain201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpgradeElasticsearchDomainResponse:
        """Allows you to either upgrade your domain or perform an Upgrade eligibility check to a compatible
        Elasticsearch version.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceAlreadyExistsException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.upgrade_elasticsearch_domain(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncEsWithRawResponse:
        return self._with_raw_response


class EsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        AcceptInboundCrossClusterSearchConnectionResponse, AcceptInboundCrossClusterSearchConnectionErrorBody
    ]:
        """Allows the destination domain owner to accept an inbound cross-cluster search connection request.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/accept"
            ),
            path_params=[param[str]("CrossClusterSearchConnectionId", cross_cluster_search_connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AcceptInboundCrossClusterSearchConnectionResponse],
            error_mapper=accept_inbound_cross_cluster_search_connection_error_mapper,
            request_options=request_options,
        )

    def authorize_vpc_endpoint_access(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainAuthorizeVpcEndpointAccess202111Request
            | OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorizeVpcEndpointAccessResponse, AuthorizeVpcEndpointAccessErrorBody]:
        """Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to provide access to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/authorizeVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainAuthorizeVpcEndpointAccess202111Request
                    | OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AuthorizeVpcEndpointAccessResponse],
            error_mapper=authorize_vpc_endpoint_access_error_mapper,
            request_options=request_options,
        )

    def authorize_vpc_endpoint_access1(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainAuthorizeVpcEndpointAccess201511Request | EsDomainAuthorizeVpcEndpointAccess201511RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorizeVpcEndpointAccessResponse, AuthorizeVpcEndpointAccess1ErrorBody]:
        """Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to provide access to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/authorizeVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    EsDomainAuthorizeVpcEndpointAccess201511Request
                    | EsDomainAuthorizeVpcEndpointAccess201511RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AuthorizeVpcEndpointAccessResponse],
            error_mapper=authorize_vpc_endpoint_access1_error_mapper,
            request_options=request_options,
        )

    def cancel_elasticsearch_service_software_update(
        self,
        *,
        body: EsServiceSoftwareUpdateCancel201511Request | EsServiceSoftwareUpdateCancel201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelElasticsearchServiceSoftwareUpdateResponse, CancelElasticsearchServiceSoftwareUpdateErrorBody]:
        """Cancels a scheduled service software update for an Amazon ES domain. You can only perform this operation
        before the AutomatedUpdateDate and when the UpdateStatus is in the PENDING_UPDATE state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/serviceSoftwareUpdate/cancel"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EsServiceSoftwareUpdateCancel201511Request | EsServiceSoftwareUpdateCancel201511RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelElasticsearchServiceSoftwareUpdateResponse],
            error_mapper=cancel_elasticsearch_service_software_update_error_mapper,
            request_options=request_options,
        )

    def create_elasticsearch_domain(
        self,
        *,
        body: EsDomain201511Request | EsDomain201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateElasticsearchDomainResponse, CreateElasticsearchDomainErrorBody]:
        """Creates a new Elasticsearch domain. For more information, see Creating Elasticsearch Domains in the Amazon
        Elasticsearch Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/domain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsDomain201511Request | EsDomain201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateElasticsearchDomainResponse],
            error_mapper=create_elasticsearch_domain_error_mapper,
            request_options=request_options,
        )

    def create_outbound_cross_cluster_search_connection(
        self,
        *,
        body: EsCcsOutboundConnection201511Request | EsCcsOutboundConnection201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CreateOutboundCrossClusterSearchConnectionResponse, CreateOutboundCrossClusterSearchConnectionErrorBody
    ]:
        """Creates a new cross-cluster search connection from a source domain to a destination domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/outboundConnection"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsCcsOutboundConnection201511Request | EsCcsOutboundConnection201511RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateOutboundCrossClusterSearchConnectionResponse],
            error_mapper=create_outbound_cross_cluster_search_connection_error_mapper,
            request_options=request_options,
        )

    def create_vpc_endpoint(
        self,
        *,
        body: EsVpcEndpoints201511Request | EsVpcEndpoints201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVpcEndpointResponse, CreateVpcEndpointErrorBody]:
        """Creates an Amazon OpenSearch Service-managed VPC endpoint.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/vpcEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsVpcEndpoints201511Request | EsVpcEndpoints201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateVpcEndpointResponse],
            error_mapper=create_vpc_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_elasticsearch_domain(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteElasticsearchDomainResponse, DeleteElasticsearchDomainErrorBody]:
        """Permanently deletes the specified Elasticsearch domain and all of its data. Once a domain is deleted, it
        cannot be recovered.

        Args:
            domain_name: The name of the Elasticsearch domain that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteElasticsearchDomainResponse],
            error_mapper=delete_elasticsearch_domain_error_mapper,
            request_options=request_options,
        )

    def delete_elasticsearch_service_role(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteElasticsearchServiceRoleErrorBody]:
        """Deletes the service-linked role that Elasticsearch Service uses to manage and maintain VPC domains. Role
        deletion will fail if any existing VPC domains use the role. You must delete any such Elasticsearch domains
        before deleting the role. See Deleting Elasticsearch Service Role in VPC Endpoints for Amazon Elasticsearch
        Service Domains.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/role"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_elasticsearch_service_role_error_mapper,
            request_options=request_options,
        )

    def delete_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        DeleteInboundCrossClusterSearchConnectionResponse, DeleteInboundCrossClusterSearchConnectionErrorBody
    ]:
        """Allows the destination domain owner to delete an existing inbound cross-cluster search connection.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}"
            ),
            path_params=[param[str]("CrossClusterSearchConnectionId", cross_cluster_search_connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteInboundCrossClusterSearchConnectionResponse],
            error_mapper=delete_inbound_cross_cluster_search_connection_error_mapper,
            request_options=request_options,
        )

    def delete_outbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        DeleteOutboundCrossClusterSearchConnectionResponse, DeleteOutboundCrossClusterSearchConnectionErrorBody
    ]:
        """Allows the source domain owner to delete an existing outbound cross-cluster search connection.

        Args:
            cross_cluster_search_connection_id: The id of the outbound connection that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/outboundConnection/{CrossClusterSearchConnectionId}"
            ),
            path_params=[param[str]("CrossClusterSearchConnectionId", cross_cluster_search_connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteOutboundCrossClusterSearchConnectionResponse],
            error_mapper=delete_outbound_cross_cluster_search_connection_error_mapper,
            request_options=request_options,
        )

    def delete_vpc_endpoint(
        self, vpc_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteVpcEndpointResponse, DeleteVpcEndpointErrorBody]:
        """Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.

        Args:
            vpc_endpoint_id: The unique identifier of the endpoint to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/vpcEndpoints/{VpcEndpointId}"
            ),
            path_params=[param[str]("VpcEndpointId", vpc_endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteVpcEndpointResponse],
            error_mapper=delete_vpc_endpoint_error_mapper,
            request_options=request_options,
        )

    def describe_domain_auto_tunes(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDomainAutoTunesResponse, DescribeDomainAutoTunesErrorBody]:
        """Returns the list of optimizations that Auto-Tune has made to an Amazon OpenSearch Service domain. For more
        information, see Auto-Tune for Amazon OpenSearch Service.

        Args:
            domain_name: Name of the domain that you want Auto-Tune details about.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeDomainAutoTunes operation returns a nextToken, you can include the
                returned nextToken in subsequent DescribeDomainAutoTunes operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/autoTunes"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainAutoTunesResponse],
            error_mapper=describe_domain_auto_tunes_error_mapper,
            request_options=request_options,
        )

    def describe_domain_auto_tunes1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EsDescribeDomainAutoTunesResponse, DescribeDomainAutoTunes1ErrorBody]:
        """Provides scheduled Auto-Tune action details for the Elasticsearch domain, such as Auto-Tune action type,
        description, severity, and scheduled date.

        Args:
            domain_name: Specifies the domain name for which you want Auto-Tune action details.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken is sent in case the earlier API call results contain the NextToken. It is used for
                pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/autoTunes"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsDescribeDomainAutoTunesResponse],
            error_mapper=describe_domain_auto_tunes1_error_mapper,
            request_options=request_options,
        )

    def describe_domain_change_progress(
        self, domain_name: str, *, changeid: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainChangeProgressResponse, DescribeDomainChangeProgressErrorBody]:
        """Returns information about the current blue/green deployment happening on an Amazon OpenSearch Service domain.
        For more information, see Making configuration changes in Amazon OpenSearch Service.

        Args:
            domain_name: The name of the domain to get progress information for.
            changeid: The specific change ID for which you want to get progress information. If omitted, the request
                returns information about the most recent configuration change.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/progress"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("changeid", changeid)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainChangeProgressResponse],
            error_mapper=describe_domain_change_progress_error_mapper,
            request_options=request_options,
        )

    def describe_domain_change_progress1(
        self, domain_name: str, *, changeid: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainChangeProgressResponse, DescribeDomainChangeProgress1ErrorBody]:
        """Returns information about the current blue/green deployment happening on a domain, including a change ID,
        status, and progress stages.

        Args:
            domain_name: The domain you want to get the progress information about.
            changeid: The specific change ID for which you want to get progress information. This is an optional
                parameter. If omitted, the service returns information about the most recent configuration change.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/progress"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("changeid", changeid)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainChangeProgressResponse],
            error_mapper=describe_domain_change_progress1_error_mapper,
            request_options=request_options,
        )

    def describe_elasticsearch_domain(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeElasticsearchDomainResponse, DescribeElasticsearchDomainErrorBody]:
        """Returns domain configuration information about the specified Elasticsearch domain, including the domain ID,
        domain endpoint, and domain ARN.

        Args:
            domain_name: The name of the Elasticsearch domain for which you want information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeElasticsearchDomainResponse],
            error_mapper=describe_elasticsearch_domain_error_mapper,
            request_options=request_options,
        )

    def describe_elasticsearch_domain_config2(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeElasticsearchDomainConfigResponse, DescribeElasticsearchDomainConfig2ErrorBody]:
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
            error_mapper=describe_elasticsearch_domain_config2_error_mapper,
            request_options=request_options,
        )

    def describe_elasticsearch_domains(
        self,
        *,
        body: EsDomainInfo201511Request | EsDomainInfo201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeElasticsearchDomainsResponse, DescribeElasticsearchDomainsErrorBody]:
        """Returns domain configuration information about the specified Elasticsearch domains, including the domain ID,
        domain endpoint, and domain ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/domain-info"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsDomainInfo201511Request | EsDomainInfo201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeElasticsearchDomainsResponse],
            error_mapper=describe_elasticsearch_domains_error_mapper,
            request_options=request_options,
        )

    def describe_elasticsearch_instance_type_limits(
        self,
        instance_type: InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr,
        elasticsearch_version: str,
        *,
        domain_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeElasticsearchInstanceTypeLimitsResponse, DescribeElasticsearchInstanceTypeLimitsErrorBody]:
        """Describe Elasticsearch Limits for a given InstanceType and ElasticsearchVersion. When modifying existing
        Domain, specify the DomainName to know what Limits are supported for modifying.

        Args:
            instance_type: The instance type for an Elasticsearch cluster for which Elasticsearch Limits are needed.
            elasticsearch_version: Version of Elasticsearch for which Limits are needed.
            domain_name: DomainName represents the name of the Domain that we are trying to modify. This should be
                present only if we are querying for Elasticsearch Limits for existing domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/instanceTypeLimits/{ElasticsearchVersion}/{InstanceType}"
            ),
            path_params=[
                param[InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr]("InstanceType", instance_type),
                param[str]("ElasticsearchVersion", elasticsearch_version),
            ],
            query_params=[param[str | None]("domainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeElasticsearchInstanceTypeLimitsResponse],
            error_mapper=describe_elasticsearch_instance_type_limits_error_mapper,
            request_options=request_options,
        )

    def describe_inbound_cross_cluster_search_connections(
        self,
        *,
        body: EsCcsInboundConnectionSearch201511Request | EsCcsInboundConnectionSearch201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        DescribeInboundCrossClusterSearchConnectionsResponse, DescribeInboundCrossClusterSearchConnectionsErrorBody
    ]:
        """Lists all the inbound cross-cluster search connections for a destination domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/inboundConnection/search"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EsCcsInboundConnectionSearch201511Request | EsCcsInboundConnectionSearch201511RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeInboundCrossClusterSearchConnectionsResponse],
            error_mapper=describe_inbound_cross_cluster_search_connections_error_mapper,
            request_options=request_options,
        )

    def describe_outbound_cross_cluster_search_connections(
        self,
        *,
        body: EsCcsOutboundConnectionSearch201511Request | EsCcsOutboundConnectionSearch201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        DescribeOutboundCrossClusterSearchConnectionsResponse, DescribeOutboundCrossClusterSearchConnectionsErrorBody
    ]:
        """Lists all the outbound cross-cluster search connections for a source domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/outboundConnection/search"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EsCcsOutboundConnectionSearch201511Request | EsCcsOutboundConnectionSearch201511RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeOutboundCrossClusterSearchConnectionsResponse],
            error_mapper=describe_outbound_cross_cluster_search_connections_error_mapper,
            request_options=request_options,
        )

    def describe_reserved_elasticsearch_instance_offerings(
        self,
        *,
        offering_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        DescribeReservedElasticsearchInstanceOfferingsResponse, DescribeReservedElasticsearchInstanceOfferingsErrorBody
    ]:
        """Lists available reserved Elasticsearch instance offerings.

        Args:
            offering_id: The offering identifier filter value. Use this parameter to show only the available offering
                that matches the specified reservation identifier.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/reservedInstanceOfferings"
            ),
            query_params=[
                param[str | None]("offeringId", offering_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeReservedElasticsearchInstanceOfferingsResponse],
            error_mapper=describe_reserved_elasticsearch_instance_offerings_error_mapper,
            request_options=request_options,
        )

    def describe_reserved_elasticsearch_instances(
        self,
        *,
        reservation_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeReservedElasticsearchInstancesResponse, DescribeReservedElasticsearchInstancesErrorBody]:
        """Returns information about reserved Elasticsearch instances for this account.

        Args:
            reservation_id: The reserved instance identifier filter value. Use this parameter to show only the
                reservation that matches the specified reserved Elasticsearch instance ID.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/reservedInstances"
            ),
            query_params=[
                param[str | None]("reservationId", reservation_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeReservedElasticsearchInstancesResponse],
            error_mapper=describe_reserved_elasticsearch_instances_error_mapper,
            request_options=request_options,
        )

    def describe_vpc_endpoints(
        self,
        *,
        body: EsVpcEndpointsDescribe201511Request | EsVpcEndpointsDescribe201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeVpcEndpointsResponse, DescribeVpcEndpointsErrorBody]:
        """Describes one or more Amazon OpenSearch Service-managed VPC endpoints.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/vpcEndpoints/describe"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsVpcEndpointsDescribe201511Request | EsVpcEndpointsDescribe201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeVpcEndpointsResponse],
            error_mapper=describe_vpc_endpoints_error_mapper,
            request_options=request_options,
        )

    def get_compatible_elasticsearch_versions(
        self, *, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCompatibleElasticsearchVersionsResponse, GetCompatibleElasticsearchVersionsErrorBody]:
        """Returns a list of upgrade compatible Elastisearch versions. You can optionally pass a DomainName to get all
        upgrade compatible Elasticsearch versions for that specific domain.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/compatibleVersions"
            ),
            query_params=[param[str | None]("domainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCompatibleElasticsearchVersionsResponse],
            error_mapper=get_compatible_elasticsearch_versions_error_mapper,
            request_options=request_options,
        )

    def get_upgrade_history(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUpgradeHistoryResponse, GetUpgradeHistoryErrorBody]:
        """Retrieves the complete history of the last 10 upgrades performed on an Amazon OpenSearch Service domain.

        Args:
            domain_name: The name of an existing domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial GetUpgradeHistory operation returns a nextToken, you can include the returned
                nextToken in subsequent GetUpgradeHistory operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/upgradeDomain/{DomainName}/history"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetUpgradeHistoryResponse],
            error_mapper=get_upgrade_history_error_mapper,
            request_options=request_options,
        )

    def get_upgrade_history1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EsGetUpgradeHistoryResponse, GetUpgradeHistory1ErrorBody]:
        """Retrieves the complete history of the last 10 upgrades that were performed on the domain.

        Args:
            domain_name: Value sent with the request.
            max_results: Value sent with the request.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/upgradeDomain/{DomainName}/history"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsGetUpgradeHistoryResponse],
            error_mapper=get_upgrade_history1_error_mapper,
            request_options=request_options,
        )

    def get_upgrade_status(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetUpgradeStatusResponse, GetUpgradeStatusErrorBody]:
        """Returns the most recent status of the last upgrade or upgrade eligibility check performed on an Amazon
        OpenSearch Service domain.

        Args:
            domain_name: The domain of the domain to get upgrade status information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/upgradeDomain/{DomainName}/status"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetUpgradeStatusResponse],
            error_mapper=get_upgrade_status_error_mapper,
            request_options=request_options,
        )

    def get_upgrade_status1(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EsGetUpgradeStatusResponse, GetUpgradeStatus1ErrorBody]:
        """Retrieves the latest status of the last upgrade or upgrade eligibility check that was performed on the
        domain.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/upgradeDomain/{DomainName}/status"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsGetUpgradeStatusResponse],
            error_mapper=get_upgrade_status1_error_mapper,
            request_options=request_options,
        )

    def list_elasticsearch_instance_types(
        self,
        elasticsearch_version: str,
        *,
        domain_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListElasticsearchInstanceTypesResponse, ListElasticsearchInstanceTypesErrorBody]:
        """List all Elasticsearch instance types that are supported for given ElasticsearchVersion

        Args:
            elasticsearch_version: Version of Elasticsearch for which list of supported elasticsearch instance types are
                needed.
            domain_name: DomainName represents the name of the Domain that we are trying to modify. This should be
                present only if we are querying for list of available Elasticsearch instance types when modifying
                existing domain.
            max_results: Set this value to limit the number of results returned. Value provided must be greater than 30
                else it wont be honored.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/instanceTypes/{ElasticsearchVersion}"
            ),
            path_params=[param[str]("ElasticsearchVersion", elasticsearch_version)],
            query_params=[
                param[str | None]("domainName", domain_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListElasticsearchInstanceTypesResponse],
            error_mapper=list_elasticsearch_instance_types_error_mapper,
            request_options=request_options,
        )

    def list_elasticsearch_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListElasticsearchVersionsResponse, ListElasticsearchVersionsErrorBody]:
        """List all supported Elasticsearch versions

        Args:
            max_results: Set this value to limit the number of results returned. Value provided must be greater than 10
                else it wont be honored.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/versions"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListElasticsearchVersionsResponse],
            error_mapper=list_elasticsearch_versions_error_mapper,
            request_options=request_options,
        )

    def list_vpc_endpoint_access(
        self, domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListVpcEndpointAccessResponse, ListVpcEndpointAccessErrorBody]:
        """Retrieves information about each Amazon Web Services principal that is allowed to access a given Amazon
        OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to retrieve access information for.
            next_token: If your initial ListVpcEndpointAccess operation returns a nextToken, you can include the
                returned nextToken in subsequent ListVpcEndpointAccess operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/listVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListVpcEndpointAccessResponse],
            error_mapper=list_vpc_endpoint_access_error_mapper,
            request_options=request_options,
        )

    def list_vpc_endpoint_access1(
        self, domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EsListVpcEndpointAccessResponse, ListVpcEndpointAccess1ErrorBody]:
        """Retrieves information about each principal that is allowed to access a given Amazon OpenSearch Service domain
        through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to retrieve access information for.
            next_token: Provides an identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/listVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsListVpcEndpointAccessResponse],
            error_mapper=list_vpc_endpoint_access1_error_mapper,
            request_options=request_options,
        )

    def list_vpc_endpoints(
        self, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EsListVpcEndpointsResponse, ListVpcEndpointsErrorBody]:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current account and Region.

        Args:
            next_token: Identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/vpcEndpoints"),
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsListVpcEndpointsResponse],
            error_mapper=list_vpc_endpoints_error_mapper,
            request_options=request_options,
        )

    def list_vpc_endpoints_for_domain(
        self, domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListVpcEndpointsForDomainResponse, ListVpcEndpointsForDomainErrorBody]:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.

        Args:
            domain_name: The name of the domain to list associated VPC endpoints for.
            next_token: If your initial ListEndpointsForDomain operation returns a nextToken, you can include the
                returned nextToken in subsequent ListEndpointsForDomain operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/vpcEndpoints"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListVpcEndpointsForDomainResponse],
            error_mapper=list_vpc_endpoints_for_domain_error_mapper,
            request_options=request_options,
        )

    def list_vpc_endpoints_for_domain1(
        self, domain_name: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EsListVpcEndpointsForDomainResponse, ListVpcEndpointsForDomain1ErrorBody]:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.

        Args:
            domain_name: Name of the ElasticSearch domain whose VPC endpoints are to be listed.
            next_token: Provides an identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/vpcEndpoints"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EsListVpcEndpointsForDomainResponse],
            error_mapper=list_vpc_endpoints_for_domain1_error_mapper,
            request_options=request_options,
        )

    def purchase_reserved_elasticsearch_instance_offering(
        self,
        *,
        body: (
            EsPurchaseReservedInstanceOffering201511Request | EsPurchaseReservedInstanceOffering201511RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        PurchaseReservedElasticsearchInstanceOfferingResponse, PurchaseReservedElasticsearchInstanceOfferingErrorBody
    ]:
        """Allows you to purchase reserved Elasticsearch instances.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/purchaseReservedInstanceOffering"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    EsPurchaseReservedInstanceOffering201511Request
                    | EsPurchaseReservedInstanceOffering201511RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PurchaseReservedElasticsearchInstanceOfferingResponse],
            error_mapper=purchase_reserved_elasticsearch_instance_offering_error_mapper,
            request_options=request_options,
        )

    def reject_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        RejectInboundCrossClusterSearchConnectionResponse, RejectInboundCrossClusterSearchConnectionErrorBody
    ]:
        """Allows the destination domain owner to reject an inbound cross-cluster search connection request.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to reject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/reject"
            ),
            path_params=[param[str]("CrossClusterSearchConnectionId", cross_cluster_search_connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RejectInboundCrossClusterSearchConnectionResponse],
            error_mapper=reject_inbound_cross_cluster_search_connection_error_mapper,
            request_options=request_options,
        )

    def revoke_vpc_endpoint_access(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainRevokeVpcEndpointAccess202111Request
            | OpensearchDomainRevokeVpcEndpointAccess202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RevokeVpcEndpointAccessErrorBody]:
        """Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/revokeVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainRevokeVpcEndpointAccess202111Request
                    | OpensearchDomainRevokeVpcEndpointAccess202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=revoke_vpc_endpoint_access_error_mapper,
            request_options=request_options,
        )

    def revoke_vpc_endpoint_access1(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainRevokeVpcEndpointAccess201511Request | EsDomainRevokeVpcEndpointAccess201511RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RevokeVpcEndpointAccess1ErrorBody]:
        """Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/revokeVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EsDomainRevokeVpcEndpointAccess201511Request | EsDomainRevokeVpcEndpointAccess201511RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=revoke_vpc_endpoint_access1_error_mapper,
            request_options=request_options,
        )

    def start_elasticsearch_service_software_update(
        self,
        *,
        body: EsServiceSoftwareUpdateStart201511Request | EsServiceSoftwareUpdateStart201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartElasticsearchServiceSoftwareUpdateResponse, StartElasticsearchServiceSoftwareUpdateErrorBody]:
        """Schedules a service software update for an Amazon ES domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/serviceSoftwareUpdate/start"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EsServiceSoftwareUpdateStart201511Request | EsServiceSoftwareUpdateStart201511RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartElasticsearchServiceSoftwareUpdateResponse],
            error_mapper=start_elasticsearch_service_software_update_error_mapper,
            request_options=request_options,
        )

    def update_elasticsearch_domain_config2(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi
            | EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateElasticsearchDomainConfigResponse, UpdateElasticsearchDomainConfig2ErrorBody]:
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
            body=json_body[
                (
                    EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi
                    | EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateElasticsearchDomainConfigResponse],
            error_mapper=update_elasticsearch_domain_config2_error_mapper,
            request_options=request_options,
        )

    def update_vpc_endpoint(
        self,
        *,
        body: EsVpcEndpointsUpdate201511Request | EsVpcEndpointsUpdate201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVpcEndpointResponse, UpdateVpcEndpointErrorBody]:
        """Modifies an Amazon OpenSearch Service-managed interface VPC endpoint.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/vpcEndpoints/update"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsVpcEndpointsUpdate201511Request | EsVpcEndpointsUpdate201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateVpcEndpointResponse],
            error_mapper=update_vpc_endpoint_error_mapper,
            request_options=request_options,
        )

    def upgrade_elasticsearch_domain(
        self,
        *,
        body: EsUpgradeDomain201511Request | EsUpgradeDomain201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpgradeElasticsearchDomainResponse, UpgradeElasticsearchDomainErrorBody]:
        """Allows you to either upgrade your domain or perform an Upgrade eligibility check to a compatible
        Elasticsearch version.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/upgradeDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsUpgradeDomain201511Request | EsUpgradeDomain201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpgradeElasticsearchDomainResponse],
            error_mapper=upgrade_elasticsearch_domain_error_mapper,
            request_options=request_options,
        )


class AsyncEsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        AcceptInboundCrossClusterSearchConnectionResponse, AcceptInboundCrossClusterSearchConnectionErrorBody
    ]:
        """Allows the destination domain owner to accept an inbound cross-cluster search connection request.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/accept"
            ),
            path_params=[param[str]("CrossClusterSearchConnectionId", cross_cluster_search_connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AcceptInboundCrossClusterSearchConnectionResponse],
            error_mapper=accept_inbound_cross_cluster_search_connection_error_mapper,
            request_options=request_options,
        )

    async def authorize_vpc_endpoint_access(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainAuthorizeVpcEndpointAccess202111Request
            | OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorizeVpcEndpointAccessResponse, AuthorizeVpcEndpointAccessErrorBody]:
        """Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to provide access to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/authorizeVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainAuthorizeVpcEndpointAccess202111Request
                    | OpensearchDomainAuthorizeVpcEndpointAccess202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AuthorizeVpcEndpointAccessResponse],
            error_mapper=authorize_vpc_endpoint_access_error_mapper,
            request_options=request_options,
        )

    async def authorize_vpc_endpoint_access1(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainAuthorizeVpcEndpointAccess201511Request | EsDomainAuthorizeVpcEndpointAccess201511RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AuthorizeVpcEndpointAccessResponse, AuthorizeVpcEndpointAccess1ErrorBody]:
        """Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to provide access to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/authorizeVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    EsDomainAuthorizeVpcEndpointAccess201511Request
                    | EsDomainAuthorizeVpcEndpointAccess201511RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AuthorizeVpcEndpointAccessResponse],
            error_mapper=authorize_vpc_endpoint_access1_error_mapper,
            request_options=request_options,
        )

    async def cancel_elasticsearch_service_software_update(
        self,
        *,
        body: EsServiceSoftwareUpdateCancel201511Request | EsServiceSoftwareUpdateCancel201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelElasticsearchServiceSoftwareUpdateResponse, CancelElasticsearchServiceSoftwareUpdateErrorBody]:
        """Cancels a scheduled service software update for an Amazon ES domain. You can only perform this operation
        before the AutomatedUpdateDate and when the UpdateStatus is in the PENDING_UPDATE state.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/serviceSoftwareUpdate/cancel"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EsServiceSoftwareUpdateCancel201511Request | EsServiceSoftwareUpdateCancel201511RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelElasticsearchServiceSoftwareUpdateResponse],
            error_mapper=cancel_elasticsearch_service_software_update_error_mapper,
            request_options=request_options,
        )

    async def create_elasticsearch_domain(
        self,
        *,
        body: EsDomain201511Request | EsDomain201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateElasticsearchDomainResponse, CreateElasticsearchDomainErrorBody]:
        """Creates a new Elasticsearch domain. For more information, see Creating Elasticsearch Domains in the Amazon
        Elasticsearch Service Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/domain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsDomain201511Request | EsDomain201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateElasticsearchDomainResponse],
            error_mapper=create_elasticsearch_domain_error_mapper,
            request_options=request_options,
        )

    async def create_outbound_cross_cluster_search_connection(
        self,
        *,
        body: EsCcsOutboundConnection201511Request | EsCcsOutboundConnection201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        CreateOutboundCrossClusterSearchConnectionResponse, CreateOutboundCrossClusterSearchConnectionErrorBody
    ]:
        """Creates a new cross-cluster search connection from a source domain to a destination domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/outboundConnection"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsCcsOutboundConnection201511Request | EsCcsOutboundConnection201511RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateOutboundCrossClusterSearchConnectionResponse],
            error_mapper=create_outbound_cross_cluster_search_connection_error_mapper,
            request_options=request_options,
        )

    async def create_vpc_endpoint(
        self,
        *,
        body: EsVpcEndpoints201511Request | EsVpcEndpoints201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVpcEndpointResponse, CreateVpcEndpointErrorBody]:
        """Creates an Amazon OpenSearch Service-managed VPC endpoint.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/vpcEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsVpcEndpoints201511Request | EsVpcEndpoints201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateVpcEndpointResponse],
            error_mapper=create_vpc_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_elasticsearch_domain(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteElasticsearchDomainResponse, DeleteElasticsearchDomainErrorBody]:
        """Permanently deletes the specified Elasticsearch domain and all of its data. Once a domain is deleted, it
        cannot be recovered.

        Args:
            domain_name: The name of the Elasticsearch domain that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteElasticsearchDomainResponse],
            error_mapper=delete_elasticsearch_domain_error_mapper,
            request_options=request_options,
        )

    async def delete_elasticsearch_service_role(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteElasticsearchServiceRoleErrorBody]:
        """Deletes the service-linked role that Elasticsearch Service uses to manage and maintain VPC domains. Role
        deletion will fail if any existing VPC domains use the role. You must delete any such Elasticsearch domains
        before deleting the role. See Deleting Elasticsearch Service Role in VPC Endpoints for Amazon Elasticsearch
        Service Domains.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/role"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_elasticsearch_service_role_error_mapper,
            request_options=request_options,
        )

    async def delete_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        DeleteInboundCrossClusterSearchConnectionResponse, DeleteInboundCrossClusterSearchConnectionErrorBody
    ]:
        """Allows the destination domain owner to delete an existing inbound cross-cluster search connection.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}"
            ),
            path_params=[param[str]("CrossClusterSearchConnectionId", cross_cluster_search_connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteInboundCrossClusterSearchConnectionResponse],
            error_mapper=delete_inbound_cross_cluster_search_connection_error_mapper,
            request_options=request_options,
        )

    async def delete_outbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        DeleteOutboundCrossClusterSearchConnectionResponse, DeleteOutboundCrossClusterSearchConnectionErrorBody
    ]:
        """Allows the source domain owner to delete an existing outbound cross-cluster search connection.

        Args:
            cross_cluster_search_connection_id: The id of the outbound connection that you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/outboundConnection/{CrossClusterSearchConnectionId}"
            ),
            path_params=[param[str]("CrossClusterSearchConnectionId", cross_cluster_search_connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteOutboundCrossClusterSearchConnectionResponse],
            error_mapper=delete_outbound_cross_cluster_search_connection_error_mapper,
            request_options=request_options,
        )

    async def delete_vpc_endpoint(
        self, vpc_endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteVpcEndpointResponse, DeleteVpcEndpointErrorBody]:
        """Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.

        Args:
            vpc_endpoint_id: The unique identifier of the endpoint to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/vpcEndpoints/{VpcEndpointId}"
            ),
            path_params=[param[str]("VpcEndpointId", vpc_endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteVpcEndpointResponse],
            error_mapper=delete_vpc_endpoint_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_auto_tunes(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDomainAutoTunesResponse, DescribeDomainAutoTunesErrorBody]:
        """Returns the list of optimizations that Auto-Tune has made to an Amazon OpenSearch Service domain. For more
        information, see Auto-Tune for Amazon OpenSearch Service.

        Args:
            domain_name: Name of the domain that you want Auto-Tune details about.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeDomainAutoTunes operation returns a nextToken, you can include the
                returned nextToken in subsequent DescribeDomainAutoTunes operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/autoTunes"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainAutoTunesResponse],
            error_mapper=describe_domain_auto_tunes_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_auto_tunes1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsDescribeDomainAutoTunesResponse, DescribeDomainAutoTunes1ErrorBody]:
        """Provides scheduled Auto-Tune action details for the Elasticsearch domain, such as Auto-Tune action type,
        description, severity, and scheduled date.

        Args:
            domain_name: Specifies the domain name for which you want Auto-Tune action details.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken is sent in case the earlier API call results contain the NextToken. It is used for
                pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/autoTunes"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsDescribeDomainAutoTunesResponse],
            error_mapper=describe_domain_auto_tunes1_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_change_progress(
        self, domain_name: str, *, changeid: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainChangeProgressResponse, DescribeDomainChangeProgressErrorBody]:
        """Returns information about the current blue/green deployment happening on an Amazon OpenSearch Service domain.
        For more information, see Making configuration changes in Amazon OpenSearch Service.

        Args:
            domain_name: The name of the domain to get progress information for.
            changeid: The specific change ID for which you want to get progress information. If omitted, the request
                returns information about the most recent configuration change.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/progress"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("changeid", changeid)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainChangeProgressResponse],
            error_mapper=describe_domain_change_progress_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_change_progress1(
        self, domain_name: str, *, changeid: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainChangeProgressResponse, DescribeDomainChangeProgress1ErrorBody]:
        """Returns information about the current blue/green deployment happening on a domain, including a change ID,
        status, and progress stages.

        Args:
            domain_name: The domain you want to get the progress information about.
            changeid: The specific change ID for which you want to get progress information. This is an optional
                parameter. If omitted, the service returns information about the most recent configuration change.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/progress"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("changeid", changeid)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainChangeProgressResponse],
            error_mapper=describe_domain_change_progress1_error_mapper,
            request_options=request_options,
        )

    async def describe_elasticsearch_domain(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeElasticsearchDomainResponse, DescribeElasticsearchDomainErrorBody]:
        """Returns domain configuration information about the specified Elasticsearch domain, including the domain ID,
        domain endpoint, and domain ARN.

        Args:
            domain_name: The name of the Elasticsearch domain for which you want information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeElasticsearchDomainResponse],
            error_mapper=describe_elasticsearch_domain_error_mapper,
            request_options=request_options,
        )

    async def describe_elasticsearch_domain_config2(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeElasticsearchDomainConfigResponse, DescribeElasticsearchDomainConfig2ErrorBody]:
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
            error_mapper=describe_elasticsearch_domain_config2_error_mapper,
            request_options=request_options,
        )

    async def describe_elasticsearch_domains(
        self,
        *,
        body: EsDomainInfo201511Request | EsDomainInfo201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeElasticsearchDomainsResponse, DescribeElasticsearchDomainsErrorBody]:
        """Returns domain configuration information about the specified Elasticsearch domains, including the domain ID,
        domain endpoint, and domain ARN.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/domain-info"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsDomainInfo201511Request | EsDomainInfo201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeElasticsearchDomainsResponse],
            error_mapper=describe_elasticsearch_domains_error_mapper,
            request_options=request_options,
        )

    async def describe_elasticsearch_instance_type_limits(
        self,
        instance_type: InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr,
        elasticsearch_version: str,
        *,
        domain_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeElasticsearchInstanceTypeLimitsResponse, DescribeElasticsearchInstanceTypeLimitsErrorBody]:
        """Describe Elasticsearch Limits for a given InstanceType and ElasticsearchVersion. When modifying existing
        Domain, specify the DomainName to know what Limits are supported for modifying.

        Args:
            instance_type: The instance type for an Elasticsearch cluster for which Elasticsearch Limits are needed.
            elasticsearch_version: Version of Elasticsearch for which Limits are needed.
            domain_name: DomainName represents the name of the Domain that we are trying to modify. This should be
                present only if we are querying for Elasticsearch Limits for existing domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/instanceTypeLimits/{ElasticsearchVersion}/{InstanceType}"
            ),
            path_params=[
                param[InstanceTypeDescribeElasticsearchInstanceTypeLimitsOrStr]("InstanceType", instance_type),
                param[str]("ElasticsearchVersion", elasticsearch_version),
            ],
            query_params=[param[str | None]("domainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeElasticsearchInstanceTypeLimitsResponse],
            error_mapper=describe_elasticsearch_instance_type_limits_error_mapper,
            request_options=request_options,
        )

    async def describe_inbound_cross_cluster_search_connections(
        self,
        *,
        body: EsCcsInboundConnectionSearch201511Request | EsCcsInboundConnectionSearch201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        DescribeInboundCrossClusterSearchConnectionsResponse, DescribeInboundCrossClusterSearchConnectionsErrorBody
    ]:
        """Lists all the inbound cross-cluster search connections for a destination domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/inboundConnection/search"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EsCcsInboundConnectionSearch201511Request | EsCcsInboundConnectionSearch201511RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeInboundCrossClusterSearchConnectionsResponse],
            error_mapper=describe_inbound_cross_cluster_search_connections_error_mapper,
            request_options=request_options,
        )

    async def describe_outbound_cross_cluster_search_connections(
        self,
        *,
        body: EsCcsOutboundConnectionSearch201511Request | EsCcsOutboundConnectionSearch201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        DescribeOutboundCrossClusterSearchConnectionsResponse, DescribeOutboundCrossClusterSearchConnectionsErrorBody
    ]:
        """Lists all the outbound cross-cluster search connections for a source domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/outboundConnection/search"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EsCcsOutboundConnectionSearch201511Request | EsCcsOutboundConnectionSearch201511RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeOutboundCrossClusterSearchConnectionsResponse],
            error_mapper=describe_outbound_cross_cluster_search_connections_error_mapper,
            request_options=request_options,
        )

    async def describe_reserved_elasticsearch_instance_offerings(
        self,
        *,
        offering_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        DescribeReservedElasticsearchInstanceOfferingsResponse, DescribeReservedElasticsearchInstanceOfferingsErrorBody
    ]:
        """Lists available reserved Elasticsearch instance offerings.

        Args:
            offering_id: The offering identifier filter value. Use this parameter to show only the available offering
                that matches the specified reservation identifier.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/reservedInstanceOfferings"
            ),
            query_params=[
                param[str | None]("offeringId", offering_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeReservedElasticsearchInstanceOfferingsResponse],
            error_mapper=describe_reserved_elasticsearch_instance_offerings_error_mapper,
            request_options=request_options,
        )

    async def describe_reserved_elasticsearch_instances(
        self,
        *,
        reservation_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeReservedElasticsearchInstancesResponse, DescribeReservedElasticsearchInstancesErrorBody]:
        """Returns information about reserved Elasticsearch instances for this account.

        Args:
            reservation_id: The reserved instance identifier filter value. Use this parameter to show only the
                reservation that matches the specified reserved Elasticsearch instance ID.
            max_results: Set this value to limit the number of results returned. If not specified, defaults to 100.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/reservedInstances"
            ),
            query_params=[
                param[str | None]("reservationId", reservation_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeReservedElasticsearchInstancesResponse],
            error_mapper=describe_reserved_elasticsearch_instances_error_mapper,
            request_options=request_options,
        )

    async def describe_vpc_endpoints(
        self,
        *,
        body: EsVpcEndpointsDescribe201511Request | EsVpcEndpointsDescribe201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeVpcEndpointsResponse, DescribeVpcEndpointsErrorBody]:
        """Describes one or more Amazon OpenSearch Service-managed VPC endpoints.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/vpcEndpoints/describe"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsVpcEndpointsDescribe201511Request | EsVpcEndpointsDescribe201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeVpcEndpointsResponse],
            error_mapper=describe_vpc_endpoints_error_mapper,
            request_options=request_options,
        )

    async def get_compatible_elasticsearch_versions(
        self, *, domain_name: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCompatibleElasticsearchVersionsResponse, GetCompatibleElasticsearchVersionsErrorBody]:
        """Returns a list of upgrade compatible Elastisearch versions. You can optionally pass a DomainName to get all
        upgrade compatible Elasticsearch versions for that specific domain.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/compatibleVersions"
            ),
            query_params=[param[str | None]("domainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCompatibleElasticsearchVersionsResponse],
            error_mapper=get_compatible_elasticsearch_versions_error_mapper,
            request_options=request_options,
        )

    async def get_upgrade_history(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetUpgradeHistoryResponse, GetUpgradeHistoryErrorBody]:
        """Retrieves the complete history of the last 10 upgrades performed on an Amazon OpenSearch Service domain.

        Args:
            domain_name: The name of an existing domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial GetUpgradeHistory operation returns a nextToken, you can include the returned
                nextToken in subsequent GetUpgradeHistory operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/upgradeDomain/{DomainName}/history"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetUpgradeHistoryResponse],
            error_mapper=get_upgrade_history_error_mapper,
            request_options=request_options,
        )

    async def get_upgrade_history1(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsGetUpgradeHistoryResponse, GetUpgradeHistory1ErrorBody]:
        """Retrieves the complete history of the last 10 upgrades that were performed on the domain.

        Args:
            domain_name: Value sent with the request.
            max_results: Value sent with the request.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/upgradeDomain/{DomainName}/history"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsGetUpgradeHistoryResponse],
            error_mapper=get_upgrade_history1_error_mapper,
            request_options=request_options,
        )

    async def get_upgrade_status(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetUpgradeStatusResponse, GetUpgradeStatusErrorBody]:
        """Returns the most recent status of the last upgrade or upgrade eligibility check performed on an Amazon
        OpenSearch Service domain.

        Args:
            domain_name: The domain of the domain to get upgrade status information for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/upgradeDomain/{DomainName}/status"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetUpgradeStatusResponse],
            error_mapper=get_upgrade_status_error_mapper,
            request_options=request_options,
        )

    async def get_upgrade_status1(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EsGetUpgradeStatusResponse, GetUpgradeStatus1ErrorBody]:
        """Retrieves the latest status of the last upgrade or upgrade eligibility check that was performed on the
        domain.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/upgradeDomain/{DomainName}/status"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsGetUpgradeStatusResponse],
            error_mapper=get_upgrade_status1_error_mapper,
            request_options=request_options,
        )

    async def list_elasticsearch_instance_types(
        self,
        elasticsearch_version: str,
        *,
        domain_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListElasticsearchInstanceTypesResponse, ListElasticsearchInstanceTypesErrorBody]:
        """List all Elasticsearch instance types that are supported for given ElasticsearchVersion

        Args:
            elasticsearch_version: Version of Elasticsearch for which list of supported elasticsearch instance types are
                needed.
            domain_name: DomainName represents the name of the Domain that we are trying to modify. This should be
                present only if we are querying for list of available Elasticsearch instance types when modifying
                existing domain.
            max_results: Set this value to limit the number of results returned. Value provided must be greater than 30
                else it wont be honored.
            next_token: NextToken should be sent in case if earlier API call produced result containing NextToken. It is
                used for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/instanceTypes/{ElasticsearchVersion}"
            ),
            path_params=[param[str]("ElasticsearchVersion", elasticsearch_version)],
            query_params=[
                param[str | None]("domainName", domain_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListElasticsearchInstanceTypesResponse],
            error_mapper=list_elasticsearch_instance_types_error_mapper,
            request_options=request_options,
        )

    async def list_elasticsearch_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListElasticsearchVersionsResponse, ListElasticsearchVersionsErrorBody]:
        """List all supported Elasticsearch versions

        Args:
            max_results: Set this value to limit the number of results returned. Value provided must be greater than 10
                else it wont be honored.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/versions"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListElasticsearchVersionsResponse],
            error_mapper=list_elasticsearch_versions_error_mapper,
            request_options=request_options,
        )

    async def list_vpc_endpoint_access(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVpcEndpointAccessResponse, ListVpcEndpointAccessErrorBody]:
        """Retrieves information about each Amazon Web Services principal that is allowed to access a given Amazon
        OpenSearch Service domain through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to retrieve access information for.
            next_token: If your initial ListVpcEndpointAccess operation returns a nextToken, you can include the
                returned nextToken in subsequent ListVpcEndpointAccess operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/listVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListVpcEndpointAccessResponse],
            error_mapper=list_vpc_endpoint_access_error_mapper,
            request_options=request_options,
        )

    async def list_vpc_endpoint_access1(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListVpcEndpointAccessResponse, ListVpcEndpointAccess1ErrorBody]:
        """Retrieves information about each principal that is allowed to access a given Amazon OpenSearch Service domain
        through the use of an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain to retrieve access information for.
            next_token: Provides an identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/listVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsListVpcEndpointAccessResponse],
            error_mapper=list_vpc_endpoint_access1_error_mapper,
            request_options=request_options,
        )

    async def list_vpc_endpoints(
        self, *, next_token: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EsListVpcEndpointsResponse, ListVpcEndpointsErrorBody]:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current account and Region.

        Args:
            next_token: Identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/vpcEndpoints"),
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsListVpcEndpointsResponse],
            error_mapper=list_vpc_endpoints_error_mapper,
            request_options=request_options,
        )

    async def list_vpc_endpoints_for_domain(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVpcEndpointsForDomainResponse, ListVpcEndpointsForDomainErrorBody]:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.

        Args:
            domain_name: The name of the domain to list associated VPC endpoints for.
            next_token: If your initial ListEndpointsForDomain operation returns a nextToken, you can include the
                returned nextToken in subsequent ListEndpointsForDomain operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/vpcEndpoints"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListVpcEndpointsForDomainResponse],
            error_mapper=list_vpc_endpoints_for_domain_error_mapper,
            request_options=request_options,
        )

    async def list_vpc_endpoints_for_domain1(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsListVpcEndpointsForDomainResponse, ListVpcEndpointsForDomain1ErrorBody]:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain.

        Args:
            domain_name: Name of the ElasticSearch domain whose VPC endpoints are to be listed.
            next_token: Provides an identifier to allow retrieval of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/vpcEndpoints"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EsListVpcEndpointsForDomainResponse],
            error_mapper=list_vpc_endpoints_for_domain1_error_mapper,
            request_options=request_options,
        )

    async def purchase_reserved_elasticsearch_instance_offering(
        self,
        *,
        body: (
            EsPurchaseReservedInstanceOffering201511Request | EsPurchaseReservedInstanceOffering201511RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        PurchaseReservedElasticsearchInstanceOfferingResponse, PurchaseReservedElasticsearchInstanceOfferingErrorBody
    ]:
        """Allows you to purchase reserved Elasticsearch instances.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/purchaseReservedInstanceOffering"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    EsPurchaseReservedInstanceOffering201511Request
                    | EsPurchaseReservedInstanceOffering201511RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PurchaseReservedElasticsearchInstanceOfferingResponse],
            error_mapper=purchase_reserved_elasticsearch_instance_offering_error_mapper,
            request_options=request_options,
        )

    async def reject_inbound_cross_cluster_search_connection(
        self, cross_cluster_search_connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        RejectInboundCrossClusterSearchConnectionResponse, RejectInboundCrossClusterSearchConnectionErrorBody
    ]:
        """Allows the destination domain owner to reject an inbound cross-cluster search connection request.

        Args:
            cross_cluster_search_connection_id: The id of the inbound connection that you want to reject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/ccs/inboundConnection/{CrossClusterSearchConnectionId}/reject"
            ),
            path_params=[param[str]("CrossClusterSearchConnectionId", cross_cluster_search_connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RejectInboundCrossClusterSearchConnectionResponse],
            error_mapper=reject_inbound_cross_cluster_search_connection_error_mapper,
            request_options=request_options,
        )

    async def revoke_vpc_endpoint_access(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainRevokeVpcEndpointAccess202111Request
            | OpensearchDomainRevokeVpcEndpointAccess202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RevokeVpcEndpointAccessErrorBody]:
        """Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/revokeVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainRevokeVpcEndpointAccess202111Request
                    | OpensearchDomainRevokeVpcEndpointAccess202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=revoke_vpc_endpoint_access_error_mapper,
            request_options=request_options,
        )

    async def revoke_vpc_endpoint_access1(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainRevokeVpcEndpointAccess201511Request | EsDomainRevokeVpcEndpointAccess201511RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RevokeVpcEndpointAccess1ErrorBody]:
        """Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint.

        Args:
            domain_name: The name of the OpenSearch Service domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/revokeVpcEndpointAccess"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EsDomainRevokeVpcEndpointAccess201511Request | EsDomainRevokeVpcEndpointAccess201511RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=revoke_vpc_endpoint_access1_error_mapper,
            request_options=request_options,
        )

    async def start_elasticsearch_service_software_update(
        self,
        *,
        body: EsServiceSoftwareUpdateStart201511Request | EsServiceSoftwareUpdateStart201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartElasticsearchServiceSoftwareUpdateResponse, StartElasticsearchServiceSoftwareUpdateErrorBody]:
        """Schedules a service software update for an Amazon ES domain.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/serviceSoftwareUpdate/start"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                EsServiceSoftwareUpdateStart201511Request | EsServiceSoftwareUpdateStart201511RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartElasticsearchServiceSoftwareUpdateResponse],
            error_mapper=start_elasticsearch_service_software_update_error_mapper,
            request_options=request_options,
        )

    async def update_elasticsearch_domain_config2(
        self,
        domain_name: str,
        *,
        body: (
            EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi
            | EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateElasticsearchDomainConfigResponse, UpdateElasticsearchDomainConfig2ErrorBody]:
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
            body=json_body[
                (
                    EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi
                    | EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateElasticsearchDomainConfigResponse],
            error_mapper=update_elasticsearch_domain_config2_error_mapper,
            request_options=request_options,
        )

    async def update_vpc_endpoint(
        self,
        *,
        body: EsVpcEndpointsUpdate201511Request | EsVpcEndpointsUpdate201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVpcEndpointResponse, UpdateVpcEndpointErrorBody]:
        """Modifies an Amazon OpenSearch Service-managed interface VPC endpoint.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/vpcEndpoints/update"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsVpcEndpointsUpdate201511Request | EsVpcEndpointsUpdate201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateVpcEndpointResponse],
            error_mapper=update_vpc_endpoint_error_mapper,
            request_options=request_options,
        )

    async def upgrade_elasticsearch_domain(
        self,
        *,
        body: EsUpgradeDomain201511Request | EsUpgradeDomain201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpgradeElasticsearchDomainResponse, UpgradeElasticsearchDomainErrorBody]:
        """Allows you to either upgrade your domain or perform an Upgrade eligibility check to a compatible
        Elasticsearch version.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api("/2015-01-01/es/upgradeDomain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsUpgradeDomain201511Request | EsUpgradeDomain201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpgradeElasticsearchDomainResponse],
            error_mapper=upgrade_elasticsearch_domain_error_mapper,
            request_options=request_options,
        )
