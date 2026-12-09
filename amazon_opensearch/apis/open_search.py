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
from ..errors.add_direct_query_data_source_error import (
    AddDirectQueryDataSourceErrorBody,
    add_direct_query_data_source_error_mapper,
)
from ..errors.cancel_service_software_update_error import (
    CancelServiceSoftwareUpdateErrorBody,
    cancel_service_software_update_error_mapper,
)
from ..errors.compare_domain_configuration_error import (
    CompareDomainConfigurationErrorBody,
    compare_domain_configuration_error_mapper,
)
from ..errors.create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from ..errors.create_domain_error import CreateDomainErrorBody, create_domain_error_mapper
from ..errors.create_outbound_connection_error import (
    CreateOutboundConnectionErrorBody,
    create_outbound_connection_error_mapper,
)
from ..errors.create_vpc_endpoint2_error import CreateVpcEndpoint2ErrorBody, create_vpc_endpoint2_error_mapper
from ..errors.delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from ..errors.delete_direct_query_data_source_error import (
    DeleteDirectQueryDataSourceErrorBody,
    delete_direct_query_data_source_error_mapper,
)
from ..errors.delete_domain_error import DeleteDomainErrorBody, delete_domain_error_mapper
from ..errors.delete_inbound_connection_error import (
    DeleteInboundConnectionErrorBody,
    delete_inbound_connection_error_mapper,
)
from ..errors.delete_outbound_connection_error import (
    DeleteOutboundConnectionErrorBody,
    delete_outbound_connection_error_mapper,
)
from ..errors.delete_vpc_endpoint2_error import DeleteVpcEndpoint2ErrorBody, delete_vpc_endpoint2_error_mapper
from ..errors.describe_domain_error import DescribeDomainErrorBody, describe_domain_error_mapper
from ..errors.describe_domains_error import DescribeDomainsErrorBody, describe_domains_error_mapper
from ..errors.describe_inbound_connections_error import (
    DescribeInboundConnectionsErrorBody,
    describe_inbound_connections_error_mapper,
)
from ..errors.describe_insight_details_error import (
    DescribeInsightDetailsErrorBody,
    describe_insight_details_error_mapper,
)
from ..errors.describe_instance_type_limits_error import (
    DescribeInstanceTypeLimitsErrorBody,
    describe_instance_type_limits_error_mapper,
)
from ..errors.describe_outbound_connections_error import (
    DescribeOutboundConnectionsErrorBody,
    describe_outbound_connections_error_mapper,
)
from ..errors.describe_reserved_instance_offerings_error import (
    DescribeReservedInstanceOfferingsErrorBody,
    describe_reserved_instance_offerings_error_mapper,
)
from ..errors.describe_reserved_instances_error import (
    DescribeReservedInstancesErrorBody,
    describe_reserved_instances_error_mapper,
)
from ..errors.describe_vpc_endpoints2_error import DescribeVpcEndpoints2ErrorBody, describe_vpc_endpoints2_error_mapper
from ..errors.get_application_error import GetApplicationErrorBody, get_application_error_mapper
from ..errors.get_compatible_versions_error import GetCompatibleVersionsErrorBody, get_compatible_versions_error_mapper
from ..errors.get_default_application_setting_error import (
    GetDefaultApplicationSettingErrorBody,
    get_default_application_setting_error_mapper,
)
from ..errors.get_direct_query_data_source_error import (
    GetDirectQueryDataSourceErrorBody,
    get_direct_query_data_source_error_mapper,
)
from ..errors.get_migration_error import GetMigrationErrorBody, get_migration_error_mapper
from ..errors.insight_feedback_error import InsightFeedbackErrorBody, insight_feedback_error_mapper
from ..errors.list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from ..errors.list_direct_query_data_sources_error import (
    ListDirectQueryDataSourcesErrorBody,
    list_direct_query_data_sources_error_mapper,
)
from ..errors.list_insights_error import ListInsightsErrorBody, list_insights_error_mapper
from ..errors.list_instance_type_details_error import (
    ListInstanceTypeDetailsErrorBody,
    list_instance_type_details_error_mapper,
)
from ..errors.list_migrations_error import ListMigrationsErrorBody, list_migrations_error_mapper
from ..errors.list_versions_error import ListVersionsErrorBody, list_versions_error_mapper
from ..errors.list_vpc_endpoints2_error import ListVpcEndpoints2ErrorBody, list_vpc_endpoints2_error_mapper
from ..errors.purchase_reserved_instance_offering_error import (
    PurchaseReservedInstanceOfferingErrorBody,
    purchase_reserved_instance_offering_error_mapper,
)
from ..errors.put_default_application_setting_error import (
    PutDefaultApplicationSettingErrorBody,
    put_default_application_setting_error_mapper,
)
from ..errors.rollback_service_software_update_error import (
    RollbackServiceSoftwareUpdateErrorBody,
    rollback_service_software_update_error_mapper,
)
from ..errors.start_migration_error import StartMigrationErrorBody, start_migration_error_mapper
from ..errors.start_service_software_update_error import (
    StartServiceSoftwareUpdateErrorBody,
    start_service_software_update_error_mapper,
)
from ..errors.update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from ..errors.update_direct_query_data_source_error import (
    UpdateDirectQueryDataSourceErrorBody,
    update_direct_query_data_source_error_mapper,
)
from ..errors.update_vpc_endpoint2_error import UpdateVpcEndpoint2ErrorBody, update_vpc_endpoint2_error_mapper
from ..errors.upgrade_domain_error import UpgradeDomainErrorBody, upgrade_domain_error_mapper
from ..models.add_direct_query_data_source_response import AddDirectQueryDataSourceResponse
from ..models.cancel_service_software_update_response import CancelServiceSoftwareUpdateResponse
from ..models.compare_domain_configuration_response import CompareDomainConfigurationResponse
from ..models.create_application_response import CreateApplicationResponse
from ..models.create_domain_response import CreateDomainResponse
from ..models.create_outbound_connection_response import CreateOutboundConnectionResponse
from ..models.create_vpc_endpoint_response import CreateVpcEndpointResponse
from ..models.delete_domain_response import DeleteDomainResponse
from ..models.delete_inbound_connection_response import DeleteInboundConnectionResponse
from ..models.delete_outbound_connection_response import DeleteOutboundConnectionResponse
from ..models.delete_vpc_endpoint_response import DeleteVpcEndpointResponse
from ..models.describe_domain_response import DescribeDomainResponse
from ..models.describe_domains_response import DescribeDomainsResponse
from ..models.describe_inbound_connections_response import DescribeInboundConnectionsResponse
from ..models.describe_insight_details_response import DescribeInsightDetailsResponse
from ..models.describe_instance_type_limits_response import DescribeInstanceTypeLimitsResponse
from ..models.describe_outbound_connections_response import DescribeOutboundConnectionsResponse
from ..models.describe_reserved_instance_offerings_response import DescribeReservedInstanceOfferingsResponse
from ..models.describe_reserved_instances_response import DescribeReservedInstancesResponse
from ..models.describe_vpc_endpoints_response import DescribeVpcEndpointsResponse
from ..models.enums.instance_type_describe_instance_type_limits import InstanceTypeDescribeInstanceTypeLimitsOrStr
from ..models.enums.status_list_applications import StatusListApplicationsOrStr
from ..models.get_application_response import GetApplicationResponse
from ..models.get_compatible_versions_response import GetCompatibleVersionsResponse
from ..models.get_default_application_setting_response import GetDefaultApplicationSettingResponse
from ..models.get_direct_query_data_source_response import GetDirectQueryDataSourceResponse
from ..models.get_migration_response import GetMigrationResponse
from ..models.insight_feedback_response import InsightFeedbackResponse
from ..models.list_applications_response import ListApplicationsResponse
from ..models.list_direct_query_data_sources_response import ListDirectQueryDataSourcesResponse
from ..models.list_insights_response import ListInsightsResponse
from ..models.list_instance_type_details_response import ListInstanceTypeDetailsResponse
from ..models.list_migrations_response import ListMigrationsResponse
from ..models.list_versions_response import ListVersionsResponse
from ..models.list_vpc_endpoints_response import ListVpcEndpointsResponse
from ..models.opensearch_app_migrations202111_request import (
    OpensearchAppMigrations202111Request,
    OpensearchAppMigrations202111RequestDict,
)
from ..models.opensearch_application202111_request import (
    OpensearchApplication202111Request,
    OpensearchApplication202111RequestDict,
)
from ..models.opensearch_application202111_request_update_application import (
    OpensearchApplication202111RequestUpdateApplication,
    OpensearchApplication202111RequestUpdateApplicationDict,
)
from ..models.opensearch_cc_inbound_connection_search202111_request import (
    OpensearchCcInboundConnectionSearch202111Request,
    OpensearchCcInboundConnectionSearch202111RequestDict,
)
from ..models.opensearch_cc_outbound_connection202111_request import (
    OpensearchCcOutboundConnection202111Request,
    OpensearchCcOutboundConnection202111RequestDict,
)
from ..models.opensearch_cc_outbound_connection_search202111_request import (
    OpensearchCcOutboundConnectionSearch202111Request,
    OpensearchCcOutboundConnectionSearch202111RequestDict,
)
from ..models.opensearch_compare_domain_configuration202111_request import (
    OpensearchCompareDomainConfiguration202111Request,
    OpensearchCompareDomainConfiguration202111RequestDict,
)
from ..models.opensearch_default_application_setting202111_request import (
    OpensearchDefaultApplicationSetting202111Request,
    OpensearchDefaultApplicationSetting202111RequestDict,
)
from ..models.opensearch_direct_query_data_source202111_request import (
    OpensearchDirectQueryDataSource202111Request,
    OpensearchDirectQueryDataSource202111RequestDict,
)
from ..models.opensearch_direct_query_data_source202111_request_update_direct_query_data_source import (
    OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource,
    OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict,
)
from ..models.opensearch_domain202111_request import OpensearchDomain202111Request, OpensearchDomain202111RequestDict
from ..models.opensearch_domain_info202111_request import (
    OpensearchDomainInfo202111Request,
    OpensearchDomainInfo202111RequestDict,
)
from ..models.opensearch_insight_details202111_request import (
    OpensearchInsightDetails202111Request,
    OpensearchInsightDetails202111RequestDict,
)
from ..models.opensearch_insight_feedback202111_request import (
    OpensearchInsightFeedback202111Request,
    OpensearchInsightFeedback202111RequestDict,
)
from ..models.opensearch_insights202111_request import (
    OpensearchInsights202111Request,
    OpensearchInsights202111RequestDict,
)
from ..models.opensearch_purchase_reserved_instance_offering202111_request import (
    OpensearchPurchaseReservedInstanceOffering202111Request,
    OpensearchPurchaseReservedInstanceOffering202111RequestDict,
)
from ..models.opensearch_service_software_update_cancel202111_request import (
    OpensearchServiceSoftwareUpdateCancel202111Request,
    OpensearchServiceSoftwareUpdateCancel202111RequestDict,
)
from ..models.opensearch_service_software_update_rollback202111_request import (
    OpensearchServiceSoftwareUpdateRollback202111Request,
    OpensearchServiceSoftwareUpdateRollback202111RequestDict,
)
from ..models.opensearch_service_software_update_start202111_request import (
    OpensearchServiceSoftwareUpdateStart202111Request,
    OpensearchServiceSoftwareUpdateStart202111RequestDict,
)
from ..models.opensearch_upgrade_domain202111_request import (
    OpensearchUpgradeDomain202111Request,
    OpensearchUpgradeDomain202111RequestDict,
)
from ..models.opensearch_vpc_endpoints202111_request import (
    OpensearchVpcEndpoints202111Request,
    OpensearchVpcEndpoints202111RequestDict,
)
from ..models.opensearch_vpc_endpoints_describe202111_request import (
    OpensearchVpcEndpointsDescribe202111Request,
    OpensearchVpcEndpointsDescribe202111RequestDict,
)
from ..models.opensearch_vpc_endpoints_update202111_request import (
    OpensearchVpcEndpointsUpdate202111Request,
    OpensearchVpcEndpointsUpdate202111RequestDict,
)
from ..models.purchase_reserved_instance_offering_response import PurchaseReservedInstanceOfferingResponse
from ..models.put_default_application_setting_response import PutDefaultApplicationSettingResponse
from ..models.rollback_service_software_update_response import RollbackServiceSoftwareUpdateResponse
from ..models.start_migration_response import StartMigrationResponse
from ..models.start_service_software_update_response import StartServiceSoftwareUpdateResponse
from ..models.update_application_response import UpdateApplicationResponse
from ..models.update_direct_query_data_source_response import UpdateDirectQueryDataSourceResponse
from ..models.update_vpc_endpoint_response import UpdateVpcEndpointResponse
from ..models.upgrade_domain_response import UpgradeDomainResponse
from ..server.server import Server


class OpenSearch:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OpenSearchWithRawResponse(client, server, auth)

    def add_direct_query_data_source(
        self,
        *,
        body: (
            OpensearchDirectQueryDataSource202111Request | OpensearchDirectQueryDataSource202111RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddDirectQueryDataSourceResponse:
        """Adds a new data source in Amazon OpenSearch Service so that you can perform direct queries on external data.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.add_direct_query_data_source(body=body, request_options=request_options))

    def cancel_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateCancel202111Request
            | OpensearchServiceSoftwareUpdateCancel202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelServiceSoftwareUpdateResponse:
        """Cancels a scheduled service software update for an Amazon OpenSearch Service domain. You can only perform
        this operation before the AutomatedUpdateDate and when the domain's UpdateStatus is PENDING_UPDATE. For more
        information, see Service software updates in Amazon OpenSearch Service.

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
            self._with_raw_response.cancel_service_software_update(body=body, request_options=request_options)
        )

    def compare_domain_configuration(
        self,
        *,
        body: (
            OpensearchCompareDomainConfiguration202111Request
            | OpensearchCompareDomainConfiguration202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CompareDomainConfigurationResponse:
        """Compares the metadata of two domains and reports where they differ. Use this operation to check that a
        secondary domain is configured consistently with its primary before you rely on it, because replication copies
        index data but does not copy domain metadata such as index templates, ingest pipelines, or security roles. You
        choose which categories to compare. The response reports, for each category, how many items match, how many
        exist on only one domain, and which fields diverge.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.compare_domain_configuration(body=body, request_options=request_options))

    def create_application(
        self,
        *,
        body: OpensearchApplication202111Request | OpensearchApplication202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateApplicationResponse:
        """Creates an OpenSearch UI application. For more information, see Using the OpenSearch user interface in Amazon
        OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                DisabledOperationException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.create_application(body=body, request_options=request_options))

    def create_domain(
        self,
        *,
        body: OpensearchDomain202111Request | OpensearchDomain202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDomainResponse:
        """Creates an Amazon OpenSearch Service domain. For more information, see Creating and managing Amazon
        OpenSearch Service domains.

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
        return unwrap(self._with_raw_response.create_domain(body=body, request_options=request_options))

    def create_outbound_connection(
        self,
        *,
        body: (
            OpensearchCcOutboundConnection202111Request | OpensearchCcOutboundConnection202111RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateOutboundConnectionResponse:
        """Creates a new cross-cluster search connection from a source Amazon OpenSearch Service domain to a destination
        domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; LimitExceededException; ResourceAlreadyExistsException
                InternalException ``error`` is ``DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.create_outbound_connection(body=body, request_options=request_options))

    def create_vpc_endpoint2(
        self,
        *,
        body: OpensearchVpcEndpoints202111Request | OpensearchVpcEndpoints202111RequestDict | None = None,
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
        return unwrap(self._with_raw_response.create_vpc_endpoint2(body=body, request_options=request_options))

    def delete_application(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a specified OpenSearch application.

        Args:
            id_: The unique identifier of the OpenSearch application to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | AccessDeniedException | ConflictException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_application(id_, request_options=request_options))

    def delete_direct_query_data_source(
        self, data_source_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a previously configured direct query data source from Amazon OpenSearch Service.

        Args:
            data_source_name: A unique, user-defined label to identify the data source within your OpenSearch Service
                environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_direct_query_data_source(data_source_name, request_options=request_options)
        )

    def delete_domain(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDomainResponse:
        """Deletes an Amazon OpenSearch Service domain and all of its data. You can't recover a domain after you delete
        it.

        Args:
            domain_name: The name of the domain you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_domain(domain_name, request_options=request_options))

    def delete_inbound_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteInboundConnectionResponse:
        """Allows the destination Amazon OpenSearch Service domain owner to delete an existing inbound cross-cluster
        search connection. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the inbound connection to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_inbound_connection(connection_id, request_options=request_options))

    def delete_outbound_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteOutboundConnectionResponse:
        """Allows the source Amazon OpenSearch Service domain owner to delete an existing outbound cross-cluster search
        connection. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the outbound connection you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_outbound_connection(connection_id, request_options=request_options)
        )

    def delete_vpc_endpoint2(
        self, vpc_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteVpcEndpointResponse:
        """Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.

        Args:
            vpc_endpoint_id: The unique identifier of the endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_vpc_endpoint2(vpc_endpoint_id, request_options=request_options))

    def describe_domain(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDomainResponse:
        """Describes the domain configuration for the specified Amazon OpenSearch Service domain, including the domain
        ID, domain service endpoint, and domain ARN.

        Args:
            domain_name: The name of the domain that you want information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.describe_domain(domain_name, request_options=request_options))

    def describe_domains(
        self,
        *,
        body: OpensearchDomainInfo202111Request | OpensearchDomainInfo202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDomainsResponse:
        """Returns domain configuration information about the specified Amazon OpenSearch Service domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ``error`` is ``BaseExceptionModel |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.describe_domains(body=body, request_options=request_options))

    def describe_inbound_connections(
        self,
        *,
        body: (
            OpensearchCcInboundConnectionSearch202111Request
            | OpensearchCcInboundConnectionSearch202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeInboundConnectionsResponse:
        """Lists all the inbound cross-cluster search connections for a destination (remote) Amazon OpenSearch Service
        domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException InvalidPaginationTokenException ``error`` is
                ``InvalidPaginationTokenException | DisabledOperationException | RawError``."""
        return unwrap(self._with_raw_response.describe_inbound_connections(body=body, request_options=request_options))

    def describe_insight_details(
        self,
        *,
        body: OpensearchInsightDetails202111Request | OpensearchInsightDetails202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeInsightDetailsResponse:
        """Describes the details of an existing insight for an Amazon OpenSearch Service domain. Returns detailed fields
        associated with the specified insight, such as text descriptions and metric data.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.describe_insight_details(body=body, request_options=request_options))

    def describe_instance_type_limits(
        self,
        instance_type: InstanceTypeDescribeInstanceTypeLimitsOrStr,
        engine_version: str,
        *,
        domain_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeInstanceTypeLimitsResponse:
        """Describes the instance count, storage, and master node limits for a given OpenSearch or Elasticsearch version
        and instance type.

        Args:
            instance_type: The OpenSearch Service instance type for which you need limit information.
            engine_version: Version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y.
                Defaults to the latest version of OpenSearch.
            domain_name: The name of the domain. Only specify if you need the limits for an existing domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | InvalidTypeException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_instance_type_limits(
                instance_type, engine_version, domain_name=domain_name, request_options=request_options
            ),
        )

    def describe_outbound_connections(
        self,
        *,
        body: (
            OpensearchCcOutboundConnectionSearch202111Request
            | OpensearchCcOutboundConnectionSearch202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeOutboundConnectionsResponse:
        """Lists all the outbound cross-cluster connections for a local (source) Amazon OpenSearch Service domain. For
        more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException InvalidPaginationTokenException ``error`` is
                ``InvalidPaginationTokenException | DisabledOperationException | RawError``."""
        return unwrap(self._with_raw_response.describe_outbound_connections(body=body, request_options=request_options))

    def describe_reserved_instance_offerings(
        self,
        *,
        offering_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeReservedInstanceOfferingsResponse:
        """Describes the available Amazon OpenSearch Service Reserved Instance offerings for a given Region. For more
        information, see Reserved Instances in Amazon OpenSearch Service.

        Args:
            offering_id: The Reserved Instance identifier filter value. Use this parameter to show only the available
                instance types that match the specified reservation identifier.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeReservedInstanceOfferings operation returns a nextToken, you can include
                the returned nextToken in subsequent DescribeReservedInstanceOfferings operations, which returns results
                in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_reserved_instance_offerings(
                offering_id=offering_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def describe_reserved_instances(
        self,
        *,
        reservation_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeReservedInstancesResponse:
        """Describes the Amazon OpenSearch Service instances that you have reserved in a given Region. For more
        information, see Reserved Instances in Amazon OpenSearch Service.

        Args:
            reservation_id: The reserved instance identifier filter value. Use this parameter to show only the
                reservation that matches the specified reserved OpenSearch instance ID.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeReservedInstances operation returns a nextToken, you can include the
                returned nextToken in subsequent DescribeReservedInstances operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_reserved_instances(
                reservation_id=reservation_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def describe_vpc_endpoints2(
        self,
        *,
        body: (
            OpensearchVpcEndpointsDescribe202111Request | OpensearchVpcEndpointsDescribe202111RequestDict | None
        ) = None,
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
        return unwrap(self._with_raw_response.describe_vpc_endpoints2(body=body, request_options=request_options))

    def get_application(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetApplicationResponse:
        """Retrieves the configuration and status of an existing OpenSearch application.

        Args:
            id_: The unique identifier of the OpenSearch application to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.get_application(id_, request_options=request_options))

    def get_compatible_versions(
        self, *, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetCompatibleVersionsResponse:
        """Returns a map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to.

        Args:
            domain_name: The name of an existing domain. Provide this parameter to limit the results to a single domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_compatible_versions(domain_name=domain_name, request_options=request_options)
        )

    def get_default_application_setting(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDefaultApplicationSettingResponse:
        """Gets the ARN of the current default application. If the default application isn't set, the operation returns
        a resource not found error.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | InternalException |
                RawError``."""
        return unwrap(self._with_raw_response.get_default_application_setting(request_options=request_options))

    def get_direct_query_data_source(
        self, data_source_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDirectQueryDataSourceResponse:
        """Returns detailed configuration information for a specific direct query data source in Amazon OpenSearch
        Service.

        Args:
            data_source_name: A unique, user-defined label that identifies the data source within your OpenSearch
                Service environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_direct_query_data_source(data_source_name, request_options=request_options)
        )

    def get_migration(
        self, migration_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMigrationResponse:
        """Retrieves the current status and progress of a migration job, including the number of exported and imported
        objects and error details if the migration failed.

        Args:
            migration_id: The unique identifier of the migration job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; ResourceNotFoundException InternalException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.get_migration(migration_id, request_options=request_options))

    def insight_feedback(
        self,
        *,
        body: OpensearchInsightFeedback202111Request | OpensearchInsightFeedback202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> InsightFeedbackResponse:
        """Submits feedback for an existing insight in an Amazon OpenSearch Service domain. Allows users to provide a
        thumbs up or thumbs down rating and optional text feedback for a specific insight.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.insight_feedback(body=body, request_options=request_options))

    def list_applications(
        self,
        *,
        next_token: str | None = None,
        statuses: list[StatusListApplicationsOrStr] | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListApplicationsResponse:
        """Lists all OpenSearch applications under your account.

        Args:
            next_token: Value sent with the request.
            statuses: Filters the list of OpenSearch applications by status. Possible values: CREATING, UPDATING,
                DELETING, FAILED, ACTIVE, and DELETED.
            max_results: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_applications(
                next_token=next_token, statuses=statuses, max_results=max_results, request_options=request_options
            ),
        )

    def list_direct_query_data_sources(
        self, *, nexttoken: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ListDirectQueryDataSourcesResponse:
        """Lists an inventory of all the direct query data sources that you have configured within Amazon OpenSearch
        Service.

        Args:
            nexttoken: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_direct_query_data_sources(nexttoken=nexttoken, request_options=request_options)
        )

    def list_insights(
        self,
        *,
        body: OpensearchInsights202111Request | OpensearchInsights202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInsightsResponse:
        """Lists insights for an Amazon OpenSearch Service domain or Amazon Web Services account. Returns a paginated
        list of insights based on the specified entity, filters, time range, and sort order.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.list_insights(body=body, request_options=request_options))

    def list_instance_type_details(
        self,
        engine_version: str,
        *,
        domain_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        retrieve_azs: bool | None = None,
        instance_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInstanceTypeDetailsResponse:
        """Lists all instance types and available features for a given OpenSearch or Elasticsearch version.

        Args:
            engine_version: The version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or
                OpenSearch_X.Y. Defaults to the latest version of OpenSearch.
            domain_name: The name of the domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListInstanceTypeDetails operation returns a nextToken, you can include the
                returned nextToken in subsequent ListInstanceTypeDetails operations, which returns results in the next
                page.
            retrieve_azs: An optional parameter that specifies the Availability Zones for the domain.
            instance_type: An optional parameter that lists information for a given instance type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_instance_type_details(
                engine_version,
                domain_name=domain_name,
                max_results=max_results,
                next_token=next_token,
                retrieve_azs=retrieve_azs,
                instance_type=instance_type,
                request_options=request_options,
            ),
        )

    def list_migrations(
        self,
        application_id: str,
        *,
        status: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMigrationsResponse:
        """Lists migration jobs for an Amazon OpenSearch Service application. You can filter results by migration
        status. Use pagination to ensure that the operation returns quickly and successfully.

        Args:
            application_id: The unique identifier of the OpenSearch application to list migrations for.
            status: Filters the results by migration status. Valid values are PENDING, IN_PROGRESS, SUCCEEDED, and
                FAILED.
            max_results: The maximum number of results to return in a single call.
            next_token: The pagination token from a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_migrations(
                application_id,
                status=status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListVersionsResponse:
        """Lists all versions of OpenSearch and Elasticsearch that Amazon OpenSearch Service supports.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListVersions operation returns a nextToken, you can include the returned
                nextToken in subsequent ListVersions operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_versions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_vpc_endpoints2(
        self, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ListVpcEndpointsResponse:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current Amazon Web Services account and
        Region.

        Args:
            next_token: If your initial ListVpcEndpoints operation returns a nextToken, you can include the returned
                nextToken in subsequent ListVpcEndpoints operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_vpc_endpoints2(next_token=next_token, request_options=request_options)
        )

    def purchase_reserved_instance_offering(
        self,
        *,
        body: (
            OpensearchPurchaseReservedInstanceOffering202111Request
            | OpensearchPurchaseReservedInstanceOffering202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PurchaseReservedInstanceOfferingResponse:
        """Allows you to purchase Amazon OpenSearch Service Reserved Instances.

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
            self._with_raw_response.purchase_reserved_instance_offering(body=body, request_options=request_options)
        )

    def put_default_application_setting(
        self,
        *,
        body: (
            OpensearchDefaultApplicationSetting202111Request
            | OpensearchDefaultApplicationSetting202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutDefaultApplicationSettingResponse:
        """Sets the default application to the application with the specified ARN. To remove the default application,
        use the GetDefaultApplicationSetting operation to get the current default and then call the
        PutDefaultApplicationSetting with the current applications ARN and the setAsDefault parameter set to false.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.put_default_application_setting(body=body, request_options=request_options)
        )

    def rollback_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateRollback202111Request
            | OpensearchServiceSoftwareUpdateRollback202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RollbackServiceSoftwareUpdateResponse:
        """Rolls back a service software update for a domain to the previous version. For more information, see Service
        software updates in Amazon OpenSearch Service.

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
        return unwrap(
            self._with_raw_response.rollback_service_software_update(body=body, request_options=request_options)
        )

    def start_migration(
        self,
        *,
        body: OpensearchAppMigrations202111Request | OpensearchAppMigrations202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartMigrationResponse:
        """Initiates a migration job to migrate saved objects from a data source to an Amazon OpenSearch Service
        application workspace. Saved objects include dashboards, visualizations, index patterns, and searches. You can
        specify export filters to control the scope of the migration and a conflict resolution strategy for handling
        existing objects in the target workspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException; ResourceNotFoundException
                InternalException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.start_migration(body=body, request_options=request_options))

    def start_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateStart202111Request
            | OpensearchServiceSoftwareUpdateStart202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartServiceSoftwareUpdateResponse:
        """Schedules a service software update for an Amazon OpenSearch Service domain. For more information, see
        Service software updates in Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.start_service_software_update(body=body, request_options=request_options))

    def update_application(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplication202111RequestUpdateApplication
            | OpensearchApplication202111RequestUpdateApplicationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateApplicationResponse:
        """Updates the configuration and settings of an existing OpenSearch application.

        Args:
            id_: The unique identifier for the OpenSearch application to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | AccessDeniedException | ConflictException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.update_application(id_, body=body, request_options=request_options))

    def update_direct_query_data_source(
        self,
        data_source_name: str,
        *,
        body: (
            OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource
            | OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDirectQueryDataSourceResponse:
        """Updates the configuration or properties of an existing direct query data source in Amazon OpenSearch Service.

        Args:
            data_source_name: A unique, user-defined label to identify the data source within your OpenSearch Service
                environment.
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
            self._with_raw_response.update_direct_query_data_source(
                data_source_name, body=body, request_options=request_options
            ),
        )

    def update_vpc_endpoint2(
        self,
        *,
        body: OpensearchVpcEndpointsUpdate202111Request | OpensearchVpcEndpointsUpdate202111RequestDict | None = None,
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
        return unwrap(self._with_raw_response.update_vpc_endpoint2(body=body, request_options=request_options))

    def upgrade_domain(
        self,
        *,
        body: OpensearchUpgradeDomain202111Request | OpensearchUpgradeDomain202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpgradeDomainResponse:
        """Allows you to either upgrade your Amazon OpenSearch Service domain or perform an upgrade eligibility check to
        a compatible version of OpenSearch or Elasticsearch.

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
        return unwrap(self._with_raw_response.upgrade_domain(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> OpenSearchWithRawResponse:
        return self._with_raw_response


class AsyncOpenSearch:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOpenSearchWithRawResponse(client, server, auth)

    async def add_direct_query_data_source(
        self,
        *,
        body: (
            OpensearchDirectQueryDataSource202111Request | OpensearchDirectQueryDataSource202111RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddDirectQueryDataSourceResponse:
        """Adds a new data source in Amazon OpenSearch Service so that you can perform direct queries on external data.

        Args:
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
            await self._with_raw_response.add_direct_query_data_source(body=body, request_options=request_options)
        )

    async def cancel_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateCancel202111Request
            | OpensearchServiceSoftwareUpdateCancel202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelServiceSoftwareUpdateResponse:
        """Cancels a scheduled service software update for an Amazon OpenSearch Service domain. You can only perform
        this operation before the AutomatedUpdateDate and when the domain's UpdateStatus is PENDING_UPDATE. For more
        information, see Service software updates in Amazon OpenSearch Service.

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
            await self._with_raw_response.cancel_service_software_update(body=body, request_options=request_options)
        )

    async def compare_domain_configuration(
        self,
        *,
        body: (
            OpensearchCompareDomainConfiguration202111Request
            | OpensearchCompareDomainConfiguration202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CompareDomainConfigurationResponse:
        """Compares the metadata of two domains and reports where they differ. Use this operation to check that a
        secondary domain is configured consistently with its primary before you rely on it, because replication copies
        index data but does not copy domain metadata such as index templates, ingest pipelines, or security roles. You
        choose which categories to compare. The response reports, for each category, how many items match, how many
        exist on only one domain, and which fields diverge.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.compare_domain_configuration(body=body, request_options=request_options)
        )

    async def create_application(
        self,
        *,
        body: OpensearchApplication202111Request | OpensearchApplication202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateApplicationResponse:
        """Creates an OpenSearch UI application. For more information, see Using the OpenSearch user interface in Amazon
        OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                DisabledOperationException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.create_application(body=body, request_options=request_options))

    async def create_domain(
        self,
        *,
        body: OpensearchDomain202111Request | OpensearchDomain202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDomainResponse:
        """Creates an Amazon OpenSearch Service domain. For more information, see Creating and managing Amazon
        OpenSearch Service domains.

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
        return unwrap(await self._with_raw_response.create_domain(body=body, request_options=request_options))

    async def create_outbound_connection(
        self,
        *,
        body: (
            OpensearchCcOutboundConnection202111Request | OpensearchCcOutboundConnection202111RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateOutboundConnectionResponse:
        """Creates a new cross-cluster search connection from a source Amazon OpenSearch Service domain to a destination
        domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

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
            await self._with_raw_response.create_outbound_connection(body=body, request_options=request_options)
        )

    async def create_vpc_endpoint2(
        self,
        *,
        body: OpensearchVpcEndpoints202111Request | OpensearchVpcEndpoints202111RequestDict | None = None,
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
        return unwrap(await self._with_raw_response.create_vpc_endpoint2(body=body, request_options=request_options))

    async def delete_application(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a specified OpenSearch application.

        Args:
            id_: The unique identifier of the OpenSearch application to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | AccessDeniedException | ConflictException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.delete_application(id_, request_options=request_options))

    async def delete_direct_query_data_source(
        self, data_source_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a previously configured direct query data source from Amazon OpenSearch Service.

        Args:
            data_source_name: A unique, user-defined label to identify the data source within your OpenSearch Service
                environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_direct_query_data_source(
                data_source_name, request_options=request_options
            ),
        )

    async def delete_domain(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDomainResponse:
        """Deletes an Amazon OpenSearch Service domain and all of its data. You can't recover a domain after you delete
        it.

        Args:
            domain_name: The name of the domain you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.delete_domain(domain_name, request_options=request_options))

    async def delete_inbound_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteInboundConnectionResponse:
        """Allows the destination Amazon OpenSearch Service domain owner to delete an existing inbound cross-cluster
        search connection. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the inbound connection to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_inbound_connection(connection_id, request_options=request_options)
        )

    async def delete_outbound_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteOutboundConnectionResponse:
        """Allows the source Amazon OpenSearch Service domain owner to delete an existing outbound cross-cluster search
        connection. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the outbound connection you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_outbound_connection(connection_id, request_options=request_options)
        )

    async def delete_vpc_endpoint2(
        self, vpc_endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteVpcEndpointResponse:
        """Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.

        Args:
            vpc_endpoint_id: The unique identifier of the endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_vpc_endpoint2(vpc_endpoint_id, request_options=request_options)
        )

    async def describe_domain(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDomainResponse:
        """Describes the domain configuration for the specified Amazon OpenSearch Service domain, including the domain
        ID, domain service endpoint, and domain ARN.

        Args:
            domain_name: The name of the domain that you want information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.describe_domain(domain_name, request_options=request_options))

    async def describe_domains(
        self,
        *,
        body: OpensearchDomainInfo202111Request | OpensearchDomainInfo202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDomainsResponse:
        """Returns domain configuration information about the specified Amazon OpenSearch Service domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ``error`` is ``BaseExceptionModel |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.describe_domains(body=body, request_options=request_options))

    async def describe_inbound_connections(
        self,
        *,
        body: (
            OpensearchCcInboundConnectionSearch202111Request
            | OpensearchCcInboundConnectionSearch202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeInboundConnectionsResponse:
        """Lists all the inbound cross-cluster search connections for a destination (remote) Amazon OpenSearch Service
        domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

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
            await self._with_raw_response.describe_inbound_connections(body=body, request_options=request_options)
        )

    async def describe_insight_details(
        self,
        *,
        body: OpensearchInsightDetails202111Request | OpensearchInsightDetails202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeInsightDetailsResponse:
        """Describes the details of an existing insight for an Amazon OpenSearch Service domain. Returns detailed fields
        associated with the specified insight, such as text descriptions and metric data.

        Args:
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
            await self._with_raw_response.describe_insight_details(body=body, request_options=request_options)
        )

    async def describe_instance_type_limits(
        self,
        instance_type: InstanceTypeDescribeInstanceTypeLimitsOrStr,
        engine_version: str,
        *,
        domain_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeInstanceTypeLimitsResponse:
        """Describes the instance count, storage, and master node limits for a given OpenSearch or Elasticsearch version
        and instance type.

        Args:
            instance_type: The OpenSearch Service instance type for which you need limit information.
            engine_version: Version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y.
                Defaults to the latest version of OpenSearch.
            domain_name: The name of the domain. Only specify if you need the limits for an existing domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException InvalidTypeException; LimitExceededException;
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | InvalidTypeException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_instance_type_limits(
                instance_type, engine_version, domain_name=domain_name, request_options=request_options
            ),
        )

    async def describe_outbound_connections(
        self,
        *,
        body: (
            OpensearchCcOutboundConnectionSearch202111Request
            | OpensearchCcOutboundConnectionSearch202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeOutboundConnectionsResponse:
        """Lists all the outbound cross-cluster connections for a local (source) Amazon OpenSearch Service domain. For
        more information, see Cross-cluster search for Amazon OpenSearch Service.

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
            await self._with_raw_response.describe_outbound_connections(body=body, request_options=request_options)
        )

    async def describe_reserved_instance_offerings(
        self,
        *,
        offering_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeReservedInstanceOfferingsResponse:
        """Describes the available Amazon OpenSearch Service Reserved Instance offerings for a given Region. For more
        information, see Reserved Instances in Amazon OpenSearch Service.

        Args:
            offering_id: The Reserved Instance identifier filter value. Use this parameter to show only the available
                instance types that match the specified reservation identifier.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeReservedInstanceOfferings operation returns a nextToken, you can include
                the returned nextToken in subsequent DescribeReservedInstanceOfferings operations, which returns results
                in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_reserved_instance_offerings(
                offering_id=offering_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def describe_reserved_instances(
        self,
        *,
        reservation_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeReservedInstancesResponse:
        """Describes the Amazon OpenSearch Service instances that you have reserved in a given Region. For more
        information, see Reserved Instances in Amazon OpenSearch Service.

        Args:
            reservation_id: The reserved instance identifier filter value. Use this parameter to show only the
                reservation that matches the specified reserved OpenSearch instance ID.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeReservedInstances operation returns a nextToken, you can include the
                returned nextToken in subsequent DescribeReservedInstances operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_reserved_instances(
                reservation_id=reservation_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def describe_vpc_endpoints2(
        self,
        *,
        body: (
            OpensearchVpcEndpointsDescribe202111Request | OpensearchVpcEndpointsDescribe202111RequestDict | None
        ) = None,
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
        return unwrap(await self._with_raw_response.describe_vpc_endpoints2(body=body, request_options=request_options))

    async def get_application(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetApplicationResponse:
        """Retrieves the configuration and status of an existing OpenSearch application.

        Args:
            id_: The unique identifier of the OpenSearch application to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.get_application(id_, request_options=request_options))

    async def get_compatible_versions(
        self, *, domain_name: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCompatibleVersionsResponse:
        """Returns a map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to.

        Args:
            domain_name: The name of an existing domain. Provide this parameter to limit the results to a single domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_compatible_versions(
                domain_name=domain_name, request_options=request_options
            ),
        )

    async def get_default_application_setting(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDefaultApplicationSettingResponse:
        """Gets the ARN of the current default application. If the default application isn't set, the operation returns
        a resource not found error.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | InternalException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_default_application_setting(request_options=request_options))

    async def get_direct_query_data_source(
        self, data_source_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDirectQueryDataSourceResponse:
        """Returns detailed configuration information for a specific direct query data source in Amazon OpenSearch
        Service.

        Args:
            data_source_name: A unique, user-defined label that identifies the data source within your OpenSearch
                Service environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_direct_query_data_source(
                data_source_name, request_options=request_options
            ),
        )

    async def get_migration(
        self, migration_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMigrationResponse:
        """Retrieves the current status and progress of a migration job, including the number of exported and imported
        objects and error details if the migration failed.

        Args:
            migration_id: The unique identifier of the migration job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; ResourceNotFoundException InternalException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.get_migration(migration_id, request_options=request_options))

    async def insight_feedback(
        self,
        *,
        body: OpensearchInsightFeedback202111Request | OpensearchInsightFeedback202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> InsightFeedbackResponse:
        """Submits feedback for an existing insight in an Amazon OpenSearch Service domain. Allows users to provide a
        thumbs up or thumbs down rating and optional text feedback for a specific insight.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.insight_feedback(body=body, request_options=request_options))

    async def list_applications(
        self,
        *,
        next_token: str | None = None,
        statuses: list[StatusListApplicationsOrStr] | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListApplicationsResponse:
        """Lists all OpenSearch applications under your account.

        Args:
            next_token: Value sent with the request.
            statuses: Filters the list of OpenSearch applications by status. Possible values: CREATING, UPDATING,
                DELETING, FAILED, ACTIVE, and DELETED.
            max_results: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException DisabledOperationException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_applications(
                next_token=next_token, statuses=statuses, max_results=max_results, request_options=request_options
            ),
        )

    async def list_direct_query_data_sources(
        self, *, nexttoken: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListDirectQueryDataSourcesResponse:
        """Lists an inventory of all the direct query data sources that you have configured within Amazon OpenSearch
        Service.

        Args:
            nexttoken: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_direct_query_data_sources(
                nexttoken=nexttoken, request_options=request_options
            ),
        )

    async def list_insights(
        self,
        *,
        body: OpensearchInsights202111Request | OpensearchInsights202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInsightsResponse:
        """Lists insights for an Amazon OpenSearch Service domain or Amazon Web Services account. Returns a paginated
        list of insights based on the specified entity, filters, time range, and sort order.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; LimitExceededException;
                ResourceNotFoundException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.list_insights(body=body, request_options=request_options))

    async def list_instance_type_details(
        self,
        engine_version: str,
        *,
        domain_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        retrieve_azs: bool | None = None,
        instance_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInstanceTypeDetailsResponse:
        """Lists all instance types and available features for a given OpenSearch or Elasticsearch version.

        Args:
            engine_version: The version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or
                OpenSearch_X.Y. Defaults to the latest version of OpenSearch.
            domain_name: The name of the domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListInstanceTypeDetails operation returns a nextToken, you can include the
                returned nextToken in subsequent ListInstanceTypeDetails operations, which returns results in the next
                page.
            retrieve_azs: An optional parameter that specifies the Availability Zones for the domain.
            instance_type: An optional parameter that lists information for a given instance type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_instance_type_details(
                engine_version,
                domain_name=domain_name,
                max_results=max_results,
                next_token=next_token,
                retrieve_azs=retrieve_azs,
                instance_type=instance_type,
                request_options=request_options,
            ),
        )

    async def list_migrations(
        self,
        application_id: str,
        *,
        status: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMigrationsResponse:
        """Lists migration jobs for an Amazon OpenSearch Service application. You can filter results by migration
        status. Use pagination to ensure that the operation returns quickly and successfully.

        Args:
            application_id: The unique identifier of the OpenSearch application to list migrations for.
            status: Filters the results by migration status. Valid values are PENDING, IN_PROGRESS, SUCCEEDED, and
                FAILED.
            max_results: The maximum number of results to return in a single call.
            next_token: The pagination token from a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ValidationException ``error``
                is ``ValidationException | AccessDeniedException | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_migrations(
                application_id,
                status=status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListVersionsResponse:
        """Lists all versions of OpenSearch and Elasticsearch that Amazon OpenSearch Service supports.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListVersions operation returns a nextToken, you can include the returned
                nextToken in subsequent ListVersions operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException InternalException ResourceNotFoundException ``error`` is
                ``BaseExceptionModel | ResourceNotFoundException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_versions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_vpc_endpoints2(
        self, *, next_token: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListVpcEndpointsResponse:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current Amazon Web Services account and
        Region.

        Args:
            next_token: If your initial ListVpcEndpoints operation returns a nextToken, you can include the returned
                nextToken in subsequent ListVpcEndpoints operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException DisabledOperationException InternalException ``error`` is ``BaseExceptionModel |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_vpc_endpoints2(next_token=next_token, request_options=request_options)
        )

    async def purchase_reserved_instance_offering(
        self,
        *,
        body: (
            OpensearchPurchaseReservedInstanceOffering202111Request
            | OpensearchPurchaseReservedInstanceOffering202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PurchaseReservedInstanceOfferingResponse:
        """Allows you to purchase Amazon OpenSearch Service Reserved Instances.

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
            await self._with_raw_response.purchase_reserved_instance_offering(
                body=body, request_options=request_options
            ),
        )

    async def put_default_application_setting(
        self,
        *,
        body: (
            OpensearchDefaultApplicationSetting202111Request
            | OpensearchDefaultApplicationSetting202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutDefaultApplicationSettingResponse:
        """Sets the default application to the application with the specified ARN. To remove the default application,
        use the GetDefaultApplicationSetting operation to get the current default and then call the
        PutDefaultApplicationSetting with the current applications ARN and the setAsDefault parameter set to false.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalException ResourceNotFoundException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.put_default_application_setting(body=body, request_options=request_options)
        )

    async def rollback_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateRollback202111Request
            | OpensearchServiceSoftwareUpdateRollback202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RollbackServiceSoftwareUpdateResponse:
        """Rolls back a service software update for a domain to the previous version. For more information, see Service
        software updates in Amazon OpenSearch Service.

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
        return unwrap(
            await self._with_raw_response.rollback_service_software_update(body=body, request_options=request_options)
        )

    async def start_migration(
        self,
        *,
        body: OpensearchAppMigrations202111Request | OpensearchAppMigrations202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartMigrationResponse:
        """Initiates a migration job to migrate saved objects from a data source to an Amazon OpenSearch Service
        application workspace. Saved objects include dashboards, visualizations, index patterns, and searches. You can
        specify export filters to control the scope of the migration and a conflict resolution strategy for handling
        existing objects in the target workspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException; ResourceNotFoundException
                InternalException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.start_migration(body=body, request_options=request_options))

    async def start_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateStart202111Request
            | OpensearchServiceSoftwareUpdateStart202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartServiceSoftwareUpdateResponse:
        """Schedules a service software update for an Amazon OpenSearch Service domain. For more information, see
        Service software updates in Amazon OpenSearch Service.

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
            await self._with_raw_response.start_service_software_update(body=body, request_options=request_options)
        )

    async def update_application(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplication202111RequestUpdateApplication
            | OpensearchApplication202111RequestUpdateApplicationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateApplicationResponse:
        """Updates the configuration and settings of an existing OpenSearch application.

        Args:
            id_: The unique identifier for the OpenSearch application to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BaseException; ValidationException ConflictException;
                DisabledOperationException; ResourceNotFoundException InternalException ``error`` is
                ``BaseExceptionModel | AccessDeniedException | ConflictException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.update_application(id_, body=body, request_options=request_options))

    async def update_direct_query_data_source(
        self,
        data_source_name: str,
        *,
        body: (
            OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource
            | OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDirectQueryDataSourceResponse:
        """Updates the configuration or properties of an existing direct query data source in Amazon OpenSearch Service.

        Args:
            data_source_name: A unique, user-defined label to identify the data source within your OpenSearch Service
                environment.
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
            await self._with_raw_response.update_direct_query_data_source(
                data_source_name, body=body, request_options=request_options
            ),
        )

    async def update_vpc_endpoint2(
        self,
        *,
        body: OpensearchVpcEndpointsUpdate202111Request | OpensearchVpcEndpointsUpdate202111RequestDict | None = None,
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
        return unwrap(await self._with_raw_response.update_vpc_endpoint2(body=body, request_options=request_options))

    async def upgrade_domain(
        self,
        *,
        body: OpensearchUpgradeDomain202111Request | OpensearchUpgradeDomain202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpgradeDomainResponse:
        """Allows you to either upgrade your Amazon OpenSearch Service domain or perform an upgrade eligibility check to
        a compatible version of OpenSearch or Elasticsearch.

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
        return unwrap(await self._with_raw_response.upgrade_domain(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOpenSearchWithRawResponse:
        return self._with_raw_response


class OpenSearchWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_direct_query_data_source(
        self,
        *,
        body: (
            OpensearchDirectQueryDataSource202111Request | OpensearchDirectQueryDataSource202111RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddDirectQueryDataSourceResponse, AddDirectQueryDataSourceErrorBody]:
        """Adds a new data source in Amazon OpenSearch Service so that you can perform direct queries on external data.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/directQueryDataSource"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchDirectQueryDataSource202111Request | OpensearchDirectQueryDataSource202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AddDirectQueryDataSourceResponse],
            error_mapper=add_direct_query_data_source_error_mapper,
            request_options=request_options,
        )

    def cancel_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateCancel202111Request
            | OpensearchServiceSoftwareUpdateCancel202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelServiceSoftwareUpdateResponse, CancelServiceSoftwareUpdateErrorBody]:
        """Cancels a scheduled service software update for an Amazon OpenSearch Service domain. You can only perform
        this operation before the AutomatedUpdateDate and when the domain's UpdateStatus is PENDING_UPDATE. For more
        information, see Service software updates in Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/serviceSoftwareUpdate/cancel"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchServiceSoftwareUpdateCancel202111Request
                    | OpensearchServiceSoftwareUpdateCancel202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelServiceSoftwareUpdateResponse],
            error_mapper=cancel_service_software_update_error_mapper,
            request_options=request_options,
        )

    def compare_domain_configuration(
        self,
        *,
        body: (
            OpensearchCompareDomainConfiguration202111Request
            | OpensearchCompareDomainConfiguration202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CompareDomainConfigurationResponse, CompareDomainConfigurationErrorBody]:
        """Compares the metadata of two domains and reports where they differ. Use this operation to check that a
        secondary domain is configured consistently with its primary before you rely on it, because replication copies
        index data but does not copy domain metadata such as index templates, ingest pipelines, or security roles. You
        choose which categories to compare. The response reports, for each category, how many items match, how many
        exist on only one domain, and which fields diverge.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/compareDomainConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchCompareDomainConfiguration202111Request
                    | OpensearchCompareDomainConfiguration202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CompareDomainConfigurationResponse],
            error_mapper=compare_domain_configuration_error_mapper,
            request_options=request_options,
        )

    def create_application(
        self,
        *,
        body: OpensearchApplication202111Request | OpensearchApplication202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]:
        """Creates an OpenSearch UI application. For more information, see Using the OpenSearch user interface in Amazon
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
                "/2021-01-01/opensearch/application"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchApplication202111Request | OpensearchApplication202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateApplicationResponse],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    def create_domain(
        self,
        *,
        body: OpensearchDomain202111Request | OpensearchDomain202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainResponse, CreateDomainErrorBody]:
        """Creates an Amazon OpenSearch Service domain. For more information, see Creating and managing Amazon
        OpenSearch Service domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchDomain202111Request | OpensearchDomain202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDomainResponse],
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    def create_outbound_connection(
        self,
        *,
        body: (
            OpensearchCcOutboundConnection202111Request | OpensearchCcOutboundConnection202111RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateOutboundConnectionResponse, CreateOutboundConnectionErrorBody]:
        """Creates a new cross-cluster search connection from a source Amazon OpenSearch Service domain to a destination
        domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/outboundConnection"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchCcOutboundConnection202111Request | OpensearchCcOutboundConnection202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateOutboundConnectionResponse],
            error_mapper=create_outbound_connection_error_mapper,
            request_options=request_options,
        )

    def create_vpc_endpoint2(
        self,
        *,
        body: OpensearchVpcEndpoints202111Request | OpensearchVpcEndpoints202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVpcEndpointResponse, CreateVpcEndpoint2ErrorBody]:
        """Creates an Amazon OpenSearch Service-managed VPC endpoint.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/vpcEndpoints"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchVpcEndpoints202111Request | OpensearchVpcEndpoints202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateVpcEndpointResponse],
            error_mapper=create_vpc_endpoint2_error_mapper,
            request_options=request_options,
        )

    def delete_application(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]:
        """Deletes a specified OpenSearch application.

        Args:
            id_: The unique identifier of the OpenSearch application to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    def delete_direct_query_data_source(
        self, data_source_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDirectQueryDataSourceErrorBody]:
        """Deletes a previously configured direct query data source from Amazon OpenSearch Service.

        Args:
            data_source_name: A unique, user-defined label to identify the data source within your OpenSearch Service
                environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/directQueryDataSource/{DataSourceName}"
            ),
            path_params=[param[str]("DataSourceName", data_source_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_direct_query_data_source_error_mapper,
            request_options=request_options,
        )

    def delete_domain(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDomainResponse, DeleteDomainErrorBody]:
        """Deletes an Amazon OpenSearch Service domain and all of its data. You can't recover a domain after you delete
        it.

        Args:
            domain_name: The name of the domain you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDomainResponse],
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    def delete_inbound_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteInboundConnectionResponse, DeleteInboundConnectionErrorBody]:
        """Allows the destination Amazon OpenSearch Service domain owner to delete an existing inbound cross-cluster
        search connection. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the inbound connection to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}"
            ),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteInboundConnectionResponse],
            error_mapper=delete_inbound_connection_error_mapper,
            request_options=request_options,
        )

    def delete_outbound_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteOutboundConnectionResponse, DeleteOutboundConnectionErrorBody]:
        """Allows the source Amazon OpenSearch Service domain owner to delete an existing outbound cross-cluster search
        connection. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the outbound connection you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/outboundConnection/{ConnectionId}"
            ),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteOutboundConnectionResponse],
            error_mapper=delete_outbound_connection_error_mapper,
            request_options=request_options,
        )

    def delete_vpc_endpoint2(
        self, vpc_endpoint_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteVpcEndpointResponse, DeleteVpcEndpoint2ErrorBody]:
        """Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.

        Args:
            vpc_endpoint_id: The unique identifier of the endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/vpcEndpoints/{VpcEndpointId}"
            ),
            path_params=[param[str]("VpcEndpointId", vpc_endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteVpcEndpointResponse],
            error_mapper=delete_vpc_endpoint2_error_mapper,
            request_options=request_options,
        )

    def describe_domain(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainResponse, DescribeDomainErrorBody]:
        """Describes the domain configuration for the specified Amazon OpenSearch Service domain, including the domain
        ID, domain service endpoint, and domain ARN.

        Args:
            domain_name: The name of the domain that you want information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainResponse],
            error_mapper=describe_domain_error_mapper,
            request_options=request_options,
        )

    def describe_domains(
        self,
        *,
        body: OpensearchDomainInfo202111Request | OpensearchDomainInfo202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDomainsResponse, DescribeDomainsErrorBody]:
        """Returns domain configuration information about the specified Amazon OpenSearch Service domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain-info"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchDomainInfo202111Request | OpensearchDomainInfo202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainsResponse],
            error_mapper=describe_domains_error_mapper,
            request_options=request_options,
        )

    def describe_inbound_connections(
        self,
        *,
        body: (
            OpensearchCcInboundConnectionSearch202111Request
            | OpensearchCcInboundConnectionSearch202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeInboundConnectionsResponse, DescribeInboundConnectionsErrorBody]:
        """Lists all the inbound cross-cluster search connections for a destination (remote) Amazon OpenSearch Service
        domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/inboundConnection/search"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchCcInboundConnectionSearch202111Request
                    | OpensearchCcInboundConnectionSearch202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeInboundConnectionsResponse],
            error_mapper=describe_inbound_connections_error_mapper,
            request_options=request_options,
        )

    def describe_insight_details(
        self,
        *,
        body: OpensearchInsightDetails202111Request | OpensearchInsightDetails202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeInsightDetailsResponse, DescribeInsightDetailsErrorBody]:
        """Describes the details of an existing insight for an Amazon OpenSearch Service domain. Returns detailed fields
        associated with the specified insight, such as text descriptions and metric data.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/insight-details"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchInsightDetails202111Request | OpensearchInsightDetails202111RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeInsightDetailsResponse],
            error_mapper=describe_insight_details_error_mapper,
            request_options=request_options,
        )

    def describe_instance_type_limits(
        self,
        instance_type: InstanceTypeDescribeInstanceTypeLimitsOrStr,
        engine_version: str,
        *,
        domain_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeInstanceTypeLimitsResponse, DescribeInstanceTypeLimitsErrorBody]:
        """Describes the instance count, storage, and master node limits for a given OpenSearch or Elasticsearch version
        and instance type.

        Args:
            instance_type: The OpenSearch Service instance type for which you need limit information.
            engine_version: Version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y.
                Defaults to the latest version of OpenSearch.
            domain_name: The name of the domain. Only specify if you need the limits for an existing domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/instanceTypeLimits/{EngineVersion}/{InstanceType}"
            ),
            path_params=[
                param[InstanceTypeDescribeInstanceTypeLimitsOrStr]("InstanceType", instance_type),
                param[str]("EngineVersion", engine_version),
            ],
            query_params=[param[str | None]("domainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeInstanceTypeLimitsResponse],
            error_mapper=describe_instance_type_limits_error_mapper,
            request_options=request_options,
        )

    def describe_outbound_connections(
        self,
        *,
        body: (
            OpensearchCcOutboundConnectionSearch202111Request
            | OpensearchCcOutboundConnectionSearch202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeOutboundConnectionsResponse, DescribeOutboundConnectionsErrorBody]:
        """Lists all the outbound cross-cluster connections for a local (source) Amazon OpenSearch Service domain. For
        more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/outboundConnection/search"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchCcOutboundConnectionSearch202111Request
                    | OpensearchCcOutboundConnectionSearch202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeOutboundConnectionsResponse],
            error_mapper=describe_outbound_connections_error_mapper,
            request_options=request_options,
        )

    def describe_reserved_instance_offerings(
        self,
        *,
        offering_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeReservedInstanceOfferingsResponse, DescribeReservedInstanceOfferingsErrorBody]:
        """Describes the available Amazon OpenSearch Service Reserved Instance offerings for a given Region. For more
        information, see Reserved Instances in Amazon OpenSearch Service.

        Args:
            offering_id: The Reserved Instance identifier filter value. Use this parameter to show only the available
                instance types that match the specified reservation identifier.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeReservedInstanceOfferings operation returns a nextToken, you can include
                the returned nextToken in subsequent DescribeReservedInstanceOfferings operations, which returns results
                in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/reservedInstanceOfferings"
            ),
            query_params=[
                param[str | None]("offeringId", offering_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeReservedInstanceOfferingsResponse],
            error_mapper=describe_reserved_instance_offerings_error_mapper,
            request_options=request_options,
        )

    def describe_reserved_instances(
        self,
        *,
        reservation_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeReservedInstancesResponse, DescribeReservedInstancesErrorBody]:
        """Describes the Amazon OpenSearch Service instances that you have reserved in a given Region. For more
        information, see Reserved Instances in Amazon OpenSearch Service.

        Args:
            reservation_id: The reserved instance identifier filter value. Use this parameter to show only the
                reservation that matches the specified reserved OpenSearch instance ID.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeReservedInstances operation returns a nextToken, you can include the
                returned nextToken in subsequent DescribeReservedInstances operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/reservedInstances"
            ),
            query_params=[
                param[str | None]("reservationId", reservation_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeReservedInstancesResponse],
            error_mapper=describe_reserved_instances_error_mapper,
            request_options=request_options,
        )

    def describe_vpc_endpoints2(
        self,
        *,
        body: (
            OpensearchVpcEndpointsDescribe202111Request | OpensearchVpcEndpointsDescribe202111RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeVpcEndpointsResponse, DescribeVpcEndpoints2ErrorBody]:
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
                "/2021-01-01/opensearch/vpcEndpoints/describe"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchVpcEndpointsDescribe202111Request | OpensearchVpcEndpointsDescribe202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeVpcEndpointsResponse],
            error_mapper=describe_vpc_endpoints2_error_mapper,
            request_options=request_options,
        )

    def get_application(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationResponse, GetApplicationErrorBody]:
        """Retrieves the configuration and status of an existing OpenSearch application.

        Args:
            id_: The unique identifier of the OpenSearch application to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}"
            ),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetApplicationResponse],
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    def get_compatible_versions(
        self, *, domain_name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCompatibleVersionsResponse, GetCompatibleVersionsErrorBody]:
        """Returns a map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to.

        Args:
            domain_name: The name of an existing domain. Provide this parameter to limit the results to a single domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/compatibleVersions"
            ),
            query_params=[param[str | None]("domainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCompatibleVersionsResponse],
            error_mapper=get_compatible_versions_error_mapper,
            request_options=request_options,
        )

    def get_default_application_setting(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDefaultApplicationSettingResponse, GetDefaultApplicationSettingErrorBody]:
        """Gets the ARN of the current default application. If the default application isn't set, the operation returns
        a resource not found error.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/defaultApplicationSetting"
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDefaultApplicationSettingResponse],
            error_mapper=get_default_application_setting_error_mapper,
            request_options=request_options,
        )

    def get_direct_query_data_source(
        self, data_source_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDirectQueryDataSourceResponse, GetDirectQueryDataSourceErrorBody]:
        """Returns detailed configuration information for a specific direct query data source in Amazon OpenSearch
        Service.

        Args:
            data_source_name: A unique, user-defined label that identifies the data source within your OpenSearch
                Service environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/directQueryDataSource/{DataSourceName}"
            ),
            path_params=[param[str]("DataSourceName", data_source_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDirectQueryDataSourceResponse],
            error_mapper=get_direct_query_data_source_error_mapper,
            request_options=request_options,
        )

    def get_migration(
        self, migration_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMigrationResponse, GetMigrationErrorBody]:
        """Retrieves the current status and progress of a migration job, including the number of exported and imported
        objects and error details if the migration failed.

        Args:
            migration_id: The unique identifier of the migration job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/app-migrations/{migrationId}"
            ),
            path_params=[param[str]("migrationId", migration_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMigrationResponse],
            error_mapper=get_migration_error_mapper,
            request_options=request_options,
        )

    def insight_feedback(
        self,
        *,
        body: OpensearchInsightFeedback202111Request | OpensearchInsightFeedback202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[InsightFeedbackResponse, InsightFeedbackErrorBody]:
        """Submits feedback for an existing insight in an Amazon OpenSearch Service domain. Allows users to provide a
        thumbs up or thumbs down rating and optional text feedback for a specific insight.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/insight-feedback"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchInsightFeedback202111Request | OpensearchInsightFeedback202111RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[InsightFeedbackResponse],
            error_mapper=insight_feedback_error_mapper,
            request_options=request_options,
        )

    def list_applications(
        self,
        *,
        next_token: str | None = None,
        statuses: list[StatusListApplicationsOrStr] | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]:
        """Lists all OpenSearch applications under your account.

        Args:
            next_token: Value sent with the request.
            statuses: Filters the list of OpenSearch applications by status. Possible values: CREATING, UPDATING,
                DELETING, FAILED, ACTIVE, and DELETED.
            max_results: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/list-applications"
            ),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[list[StatusListApplicationsOrStr] | None]("statuses", statuses),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListApplicationsResponse],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    def list_direct_query_data_sources(
        self, *, nexttoken: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListDirectQueryDataSourcesResponse, ListDirectQueryDataSourcesErrorBody]:
        """Lists an inventory of all the direct query data sources that you have configured within Amazon OpenSearch
        Service.

        Args:
            nexttoken: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/directQueryDataSource"
            ),
            query_params=[param[str | None]("nexttoken", nexttoken)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDirectQueryDataSourcesResponse],
            error_mapper=list_direct_query_data_sources_error_mapper,
            request_options=request_options,
        )

    def list_insights(
        self,
        *,
        body: OpensearchInsights202111Request | OpensearchInsights202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInsightsResponse, ListInsightsErrorBody]:
        """Lists insights for an Amazon OpenSearch Service domain or Amazon Web Services account. Returns a paginated
        list of insights based on the specified entity, filters, time range, and sort order.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/insights"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchInsights202111Request | OpensearchInsights202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInsightsResponse],
            error_mapper=list_insights_error_mapper,
            request_options=request_options,
        )

    def list_instance_type_details(
        self,
        engine_version: str,
        *,
        domain_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        retrieve_azs: bool | None = None,
        instance_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstanceTypeDetailsResponse, ListInstanceTypeDetailsErrorBody]:
        """Lists all instance types and available features for a given OpenSearch or Elasticsearch version.

        Args:
            engine_version: The version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or
                OpenSearch_X.Y. Defaults to the latest version of OpenSearch.
            domain_name: The name of the domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListInstanceTypeDetails operation returns a nextToken, you can include the
                returned nextToken in subsequent ListInstanceTypeDetails operations, which returns results in the next
                page.
            retrieve_azs: An optional parameter that specifies the Availability Zones for the domain.
            instance_type: An optional parameter that lists information for a given instance type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/instanceTypeDetails/{EngineVersion}"
            ),
            path_params=[param[str]("EngineVersion", engine_version)],
            query_params=[
                param[str | None]("domainName", domain_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[bool | None]("retrieveAZs", retrieve_azs),
                param[str | None]("instanceType", instance_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInstanceTypeDetailsResponse],
            error_mapper=list_instance_type_details_error_mapper,
            request_options=request_options,
        )

    def list_migrations(
        self,
        application_id: str,
        *,
        status: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMigrationsResponse, ListMigrationsErrorBody]:
        """Lists migration jobs for an Amazon OpenSearch Service application. You can filter results by migration
        status. Use pagination to ensure that the operation returns quickly and successfully.

        Args:
            application_id: The unique identifier of the OpenSearch application to list migrations for.
            status: Filters the results by migration status. Valid values are PENDING, IN_PROGRESS, SUCCEEDED, and
                FAILED.
            max_results: The maximum number of results to return in a single call.
            next_token: The pagination token from a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/app-migrations"
            ),
            query_params=[
                param[str]("applicationId", application_id),
                param[str | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMigrationsResponse],
            error_mapper=list_migrations_error_mapper,
            request_options=request_options,
        )

    def list_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVersionsResponse, ListVersionsErrorBody]:
        """Lists all versions of OpenSearch and Elasticsearch that Amazon OpenSearch Service supports.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListVersions operation returns a nextToken, you can include the returned
                nextToken in subsequent ListVersions operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/versions"
            ),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListVersionsResponse],
            error_mapper=list_versions_error_mapper,
            request_options=request_options,
        )

    def list_vpc_endpoints2(
        self, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListVpcEndpointsResponse, ListVpcEndpoints2ErrorBody]:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current Amazon Web Services account and
        Region.

        Args:
            next_token: If your initial ListVpcEndpoints operation returns a nextToken, you can include the returned
                nextToken in subsequent ListVpcEndpoints operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/vpcEndpoints"
            ),
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListVpcEndpointsResponse],
            error_mapper=list_vpc_endpoints2_error_mapper,
            request_options=request_options,
        )

    def purchase_reserved_instance_offering(
        self,
        *,
        body: (
            OpensearchPurchaseReservedInstanceOffering202111Request
            | OpensearchPurchaseReservedInstanceOffering202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PurchaseReservedInstanceOfferingResponse, PurchaseReservedInstanceOfferingErrorBody]:
        """Allows you to purchase Amazon OpenSearch Service Reserved Instances.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/purchaseReservedInstanceOffering"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchPurchaseReservedInstanceOffering202111Request
                    | OpensearchPurchaseReservedInstanceOffering202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PurchaseReservedInstanceOfferingResponse],
            error_mapper=purchase_reserved_instance_offering_error_mapper,
            request_options=request_options,
        )

    def put_default_application_setting(
        self,
        *,
        body: (
            OpensearchDefaultApplicationSetting202111Request
            | OpensearchDefaultApplicationSetting202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutDefaultApplicationSettingResponse, PutDefaultApplicationSettingErrorBody]:
        """Sets the default application to the application with the specified ARN. To remove the default application,
        use the GetDefaultApplicationSetting operation to get the current default and then call the
        PutDefaultApplicationSetting with the current applications ARN and the setAsDefault parameter set to false.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/defaultApplicationSetting"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDefaultApplicationSetting202111Request
                    | OpensearchDefaultApplicationSetting202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutDefaultApplicationSettingResponse],
            error_mapper=put_default_application_setting_error_mapper,
            request_options=request_options,
        )

    def rollback_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateRollback202111Request
            | OpensearchServiceSoftwareUpdateRollback202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RollbackServiceSoftwareUpdateResponse, RollbackServiceSoftwareUpdateErrorBody]:
        """Rolls back a service software update for a domain to the previous version. For more information, see Service
        software updates in Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/serviceSoftwareUpdate/rollback"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchServiceSoftwareUpdateRollback202111Request
                    | OpensearchServiceSoftwareUpdateRollback202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RollbackServiceSoftwareUpdateResponse],
            error_mapper=rollback_service_software_update_error_mapper,
            request_options=request_options,
        )

    def start_migration(
        self,
        *,
        body: OpensearchAppMigrations202111Request | OpensearchAppMigrations202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartMigrationResponse, StartMigrationErrorBody]:
        """Initiates a migration job to migrate saved objects from a data source to an Amazon OpenSearch Service
        application workspace. Saved objects include dashboards, visualizations, index patterns, and searches. You can
        specify export filters to control the scope of the migration and a conflict resolution strategy for handling
        existing objects in the target workspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/app-migrations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchAppMigrations202111Request | OpensearchAppMigrations202111RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartMigrationResponse],
            error_mapper=start_migration_error_mapper,
            request_options=request_options,
        )

    def start_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateStart202111Request
            | OpensearchServiceSoftwareUpdateStart202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartServiceSoftwareUpdateResponse, StartServiceSoftwareUpdateErrorBody]:
        """Schedules a service software update for an Amazon OpenSearch Service domain. For more information, see
        Service software updates in Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/serviceSoftwareUpdate/start"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchServiceSoftwareUpdateStart202111Request
                    | OpensearchServiceSoftwareUpdateStart202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartServiceSoftwareUpdateResponse],
            error_mapper=start_service_software_update_error_mapper,
            request_options=request_options,
        )

    def update_application(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplication202111RequestUpdateApplication
            | OpensearchApplication202111RequestUpdateApplicationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]:
        """Updates the configuration and settings of an existing OpenSearch application.

        Args:
            id_: The unique identifier for the OpenSearch application to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplication202111RequestUpdateApplication
                    | OpensearchApplication202111RequestUpdateApplicationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateApplicationResponse],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )

    def update_direct_query_data_source(
        self,
        data_source_name: str,
        *,
        body: (
            OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource
            | OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDirectQueryDataSourceResponse, UpdateDirectQueryDataSourceErrorBody]:
        """Updates the configuration or properties of an existing direct query data source in Amazon OpenSearch Service.

        Args:
            data_source_name: A unique, user-defined label to identify the data source within your OpenSearch Service
                environment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/directQueryDataSource/{DataSourceName}"
            ),
            path_params=[param[str]("DataSourceName", data_source_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource
                    | OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDirectQueryDataSourceResponse],
            error_mapper=update_direct_query_data_source_error_mapper,
            request_options=request_options,
        )

    def update_vpc_endpoint2(
        self,
        *,
        body: OpensearchVpcEndpointsUpdate202111Request | OpensearchVpcEndpointsUpdate202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVpcEndpointResponse, UpdateVpcEndpoint2ErrorBody]:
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
                "/2021-01-01/opensearch/vpcEndpoints/update"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchVpcEndpointsUpdate202111Request | OpensearchVpcEndpointsUpdate202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateVpcEndpointResponse],
            error_mapper=update_vpc_endpoint2_error_mapper,
            request_options=request_options,
        )

    def upgrade_domain(
        self,
        *,
        body: OpensearchUpgradeDomain202111Request | OpensearchUpgradeDomain202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpgradeDomainResponse, UpgradeDomainErrorBody]:
        """Allows you to either upgrade your Amazon OpenSearch Service domain or perform an upgrade eligibility check to
        a compatible version of OpenSearch or Elasticsearch.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/upgradeDomain"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchUpgradeDomain202111Request | OpensearchUpgradeDomain202111RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpgradeDomainResponse],
            error_mapper=upgrade_domain_error_mapper,
            request_options=request_options,
        )


class AsyncOpenSearchWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_direct_query_data_source(
        self,
        *,
        body: (
            OpensearchDirectQueryDataSource202111Request | OpensearchDirectQueryDataSource202111RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddDirectQueryDataSourceResponse, AddDirectQueryDataSourceErrorBody]:
        """Adds a new data source in Amazon OpenSearch Service so that you can perform direct queries on external data.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/directQueryDataSource"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchDirectQueryDataSource202111Request | OpensearchDirectQueryDataSource202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AddDirectQueryDataSourceResponse],
            error_mapper=add_direct_query_data_source_error_mapper,
            request_options=request_options,
        )

    async def cancel_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateCancel202111Request
            | OpensearchServiceSoftwareUpdateCancel202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelServiceSoftwareUpdateResponse, CancelServiceSoftwareUpdateErrorBody]:
        """Cancels a scheduled service software update for an Amazon OpenSearch Service domain. You can only perform
        this operation before the AutomatedUpdateDate and when the domain's UpdateStatus is PENDING_UPDATE. For more
        information, see Service software updates in Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/serviceSoftwareUpdate/cancel"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchServiceSoftwareUpdateCancel202111Request
                    | OpensearchServiceSoftwareUpdateCancel202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelServiceSoftwareUpdateResponse],
            error_mapper=cancel_service_software_update_error_mapper,
            request_options=request_options,
        )

    async def compare_domain_configuration(
        self,
        *,
        body: (
            OpensearchCompareDomainConfiguration202111Request
            | OpensearchCompareDomainConfiguration202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CompareDomainConfigurationResponse, CompareDomainConfigurationErrorBody]:
        """Compares the metadata of two domains and reports where they differ. Use this operation to check that a
        secondary domain is configured consistently with its primary before you rely on it, because replication copies
        index data but does not copy domain metadata such as index templates, ingest pipelines, or security roles. You
        choose which categories to compare. The response reports, for each category, how many items match, how many
        exist on only one domain, and which fields diverge.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/compareDomainConfiguration"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchCompareDomainConfiguration202111Request
                    | OpensearchCompareDomainConfiguration202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CompareDomainConfigurationResponse],
            error_mapper=compare_domain_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_application(
        self,
        *,
        body: OpensearchApplication202111Request | OpensearchApplication202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]:
        """Creates an OpenSearch UI application. For more information, see Using the OpenSearch user interface in Amazon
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
                "/2021-01-01/opensearch/application"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchApplication202111Request | OpensearchApplication202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateApplicationResponse],
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    async def create_domain(
        self,
        *,
        body: OpensearchDomain202111Request | OpensearchDomain202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainResponse, CreateDomainErrorBody]:
        """Creates an Amazon OpenSearch Service domain. For more information, see Creating and managing Amazon
        OpenSearch Service domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchDomain202111Request | OpensearchDomain202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDomainResponse],
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    async def create_outbound_connection(
        self,
        *,
        body: (
            OpensearchCcOutboundConnection202111Request | OpensearchCcOutboundConnection202111RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateOutboundConnectionResponse, CreateOutboundConnectionErrorBody]:
        """Creates a new cross-cluster search connection from a source Amazon OpenSearch Service domain to a destination
        domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/outboundConnection"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchCcOutboundConnection202111Request | OpensearchCcOutboundConnection202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateOutboundConnectionResponse],
            error_mapper=create_outbound_connection_error_mapper,
            request_options=request_options,
        )

    async def create_vpc_endpoint2(
        self,
        *,
        body: OpensearchVpcEndpoints202111Request | OpensearchVpcEndpoints202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateVpcEndpointResponse, CreateVpcEndpoint2ErrorBody]:
        """Creates an Amazon OpenSearch Service-managed VPC endpoint.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/vpcEndpoints"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchVpcEndpoints202111Request | OpensearchVpcEndpoints202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateVpcEndpointResponse],
            error_mapper=create_vpc_endpoint2_error_mapper,
            request_options=request_options,
        )

    async def delete_application(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteApplicationErrorBody]:
        """Deletes a specified OpenSearch application.

        Args:
            id_: The unique identifier of the OpenSearch application to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    async def delete_direct_query_data_source(
        self, data_source_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDirectQueryDataSourceErrorBody]:
        """Deletes a previously configured direct query data source from Amazon OpenSearch Service.

        Args:
            data_source_name: A unique, user-defined label to identify the data source within your OpenSearch Service
                environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/directQueryDataSource/{DataSourceName}"
            ),
            path_params=[param[str]("DataSourceName", data_source_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_direct_query_data_source_error_mapper,
            request_options=request_options,
        )

    async def delete_domain(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDomainResponse, DeleteDomainErrorBody]:
        """Deletes an Amazon OpenSearch Service domain and all of its data. You can't recover a domain after you delete
        it.

        Args:
            domain_name: The name of the domain you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDomainResponse],
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    async def delete_inbound_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteInboundConnectionResponse, DeleteInboundConnectionErrorBody]:
        """Allows the destination Amazon OpenSearch Service domain owner to delete an existing inbound cross-cluster
        search connection. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the inbound connection to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}"
            ),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteInboundConnectionResponse],
            error_mapper=delete_inbound_connection_error_mapper,
            request_options=request_options,
        )

    async def delete_outbound_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteOutboundConnectionResponse, DeleteOutboundConnectionErrorBody]:
        """Allows the source Amazon OpenSearch Service domain owner to delete an existing outbound cross-cluster search
        connection. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the outbound connection you want to permanently delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/outboundConnection/{ConnectionId}"
            ),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteOutboundConnectionResponse],
            error_mapper=delete_outbound_connection_error_mapper,
            request_options=request_options,
        )

    async def delete_vpc_endpoint2(
        self, vpc_endpoint_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteVpcEndpointResponse, DeleteVpcEndpoint2ErrorBody]:
        """Deletes an Amazon OpenSearch Service-managed interface VPC endpoint.

        Args:
            vpc_endpoint_id: The unique identifier of the endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/vpcEndpoints/{VpcEndpointId}"
            ),
            path_params=[param[str]("VpcEndpointId", vpc_endpoint_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteVpcEndpointResponse],
            error_mapper=delete_vpc_endpoint2_error_mapper,
            request_options=request_options,
        )

    async def describe_domain(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainResponse, DescribeDomainErrorBody]:
        """Describes the domain configuration for the specified Amazon OpenSearch Service domain, including the domain
        ID, domain service endpoint, and domain ARN.

        Args:
            domain_name: The name of the domain that you want information about.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainResponse],
            error_mapper=describe_domain_error_mapper,
            request_options=request_options,
        )

    async def describe_domains(
        self,
        *,
        body: OpensearchDomainInfo202111Request | OpensearchDomainInfo202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDomainsResponse, DescribeDomainsErrorBody]:
        """Returns domain configuration information about the specified Amazon OpenSearch Service domains.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain-info"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchDomainInfo202111Request | OpensearchDomainInfo202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainsResponse],
            error_mapper=describe_domains_error_mapper,
            request_options=request_options,
        )

    async def describe_inbound_connections(
        self,
        *,
        body: (
            OpensearchCcInboundConnectionSearch202111Request
            | OpensearchCcInboundConnectionSearch202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeInboundConnectionsResponse, DescribeInboundConnectionsErrorBody]:
        """Lists all the inbound cross-cluster search connections for a destination (remote) Amazon OpenSearch Service
        domain. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/inboundConnection/search"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchCcInboundConnectionSearch202111Request
                    | OpensearchCcInboundConnectionSearch202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeInboundConnectionsResponse],
            error_mapper=describe_inbound_connections_error_mapper,
            request_options=request_options,
        )

    async def describe_insight_details(
        self,
        *,
        body: OpensearchInsightDetails202111Request | OpensearchInsightDetails202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeInsightDetailsResponse, DescribeInsightDetailsErrorBody]:
        """Describes the details of an existing insight for an Amazon OpenSearch Service domain. Returns detailed fields
        associated with the specified insight, such as text descriptions and metric data.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/insight-details"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchInsightDetails202111Request | OpensearchInsightDetails202111RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeInsightDetailsResponse],
            error_mapper=describe_insight_details_error_mapper,
            request_options=request_options,
        )

    async def describe_instance_type_limits(
        self,
        instance_type: InstanceTypeDescribeInstanceTypeLimitsOrStr,
        engine_version: str,
        *,
        domain_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeInstanceTypeLimitsResponse, DescribeInstanceTypeLimitsErrorBody]:
        """Describes the instance count, storage, and master node limits for a given OpenSearch or Elasticsearch version
        and instance type.

        Args:
            instance_type: The OpenSearch Service instance type for which you need limit information.
            engine_version: Version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or OpenSearch_X.Y.
                Defaults to the latest version of OpenSearch.
            domain_name: The name of the domain. Only specify if you need the limits for an existing domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/instanceTypeLimits/{EngineVersion}/{InstanceType}"
            ),
            path_params=[
                param[InstanceTypeDescribeInstanceTypeLimitsOrStr]("InstanceType", instance_type),
                param[str]("EngineVersion", engine_version),
            ],
            query_params=[param[str | None]("domainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeInstanceTypeLimitsResponse],
            error_mapper=describe_instance_type_limits_error_mapper,
            request_options=request_options,
        )

    async def describe_outbound_connections(
        self,
        *,
        body: (
            OpensearchCcOutboundConnectionSearch202111Request
            | OpensearchCcOutboundConnectionSearch202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeOutboundConnectionsResponse, DescribeOutboundConnectionsErrorBody]:
        """Lists all the outbound cross-cluster connections for a local (source) Amazon OpenSearch Service domain. For
        more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/outboundConnection/search"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchCcOutboundConnectionSearch202111Request
                    | OpensearchCcOutboundConnectionSearch202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeOutboundConnectionsResponse],
            error_mapper=describe_outbound_connections_error_mapper,
            request_options=request_options,
        )

    async def describe_reserved_instance_offerings(
        self,
        *,
        offering_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeReservedInstanceOfferingsResponse, DescribeReservedInstanceOfferingsErrorBody]:
        """Describes the available Amazon OpenSearch Service Reserved Instance offerings for a given Region. For more
        information, see Reserved Instances in Amazon OpenSearch Service.

        Args:
            offering_id: The Reserved Instance identifier filter value. Use this parameter to show only the available
                instance types that match the specified reservation identifier.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeReservedInstanceOfferings operation returns a nextToken, you can include
                the returned nextToken in subsequent DescribeReservedInstanceOfferings operations, which returns results
                in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/reservedInstanceOfferings"
            ),
            query_params=[
                param[str | None]("offeringId", offering_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeReservedInstanceOfferingsResponse],
            error_mapper=describe_reserved_instance_offerings_error_mapper,
            request_options=request_options,
        )

    async def describe_reserved_instances(
        self,
        *,
        reservation_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeReservedInstancesResponse, DescribeReservedInstancesErrorBody]:
        """Describes the Amazon OpenSearch Service instances that you have reserved in a given Region. For more
        information, see Reserved Instances in Amazon OpenSearch Service.

        Args:
            reservation_id: The reserved instance identifier filter value. Use this parameter to show only the
                reservation that matches the specified reserved OpenSearch instance ID.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial DescribeReservedInstances operation returns a nextToken, you can include the
                returned nextToken in subsequent DescribeReservedInstances operations, which returns results in the next
                page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/reservedInstances"
            ),
            query_params=[
                param[str | None]("reservationId", reservation_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeReservedInstancesResponse],
            error_mapper=describe_reserved_instances_error_mapper,
            request_options=request_options,
        )

    async def describe_vpc_endpoints2(
        self,
        *,
        body: (
            OpensearchVpcEndpointsDescribe202111Request | OpensearchVpcEndpointsDescribe202111RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeVpcEndpointsResponse, DescribeVpcEndpoints2ErrorBody]:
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
                "/2021-01-01/opensearch/vpcEndpoints/describe"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchVpcEndpointsDescribe202111Request | OpensearchVpcEndpointsDescribe202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeVpcEndpointsResponse],
            error_mapper=describe_vpc_endpoints2_error_mapper,
            request_options=request_options,
        )

    async def get_application(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetApplicationResponse, GetApplicationErrorBody]:
        """Retrieves the configuration and status of an existing OpenSearch application.

        Args:
            id_: The unique identifier of the OpenSearch application to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}"
            ),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetApplicationResponse],
            error_mapper=get_application_error_mapper,
            request_options=request_options,
        )

    async def get_compatible_versions(
        self, *, domain_name: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCompatibleVersionsResponse, GetCompatibleVersionsErrorBody]:
        """Returns a map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to.

        Args:
            domain_name: The name of an existing domain. Provide this parameter to limit the results to a single domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/compatibleVersions"
            ),
            query_params=[param[str | None]("domainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCompatibleVersionsResponse],
            error_mapper=get_compatible_versions_error_mapper,
            request_options=request_options,
        )

    async def get_default_application_setting(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDefaultApplicationSettingResponse, GetDefaultApplicationSettingErrorBody]:
        """Gets the ARN of the current default application. If the default application isn't set, the operation returns
        a resource not found error.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/defaultApplicationSetting"
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDefaultApplicationSettingResponse],
            error_mapper=get_default_application_setting_error_mapper,
            request_options=request_options,
        )

    async def get_direct_query_data_source(
        self, data_source_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDirectQueryDataSourceResponse, GetDirectQueryDataSourceErrorBody]:
        """Returns detailed configuration information for a specific direct query data source in Amazon OpenSearch
        Service.

        Args:
            data_source_name: A unique, user-defined label that identifies the data source within your OpenSearch
                Service environment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/directQueryDataSource/{DataSourceName}"
            ),
            path_params=[param[str]("DataSourceName", data_source_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDirectQueryDataSourceResponse],
            error_mapper=get_direct_query_data_source_error_mapper,
            request_options=request_options,
        )

    async def get_migration(
        self, migration_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMigrationResponse, GetMigrationErrorBody]:
        """Retrieves the current status and progress of a migration job, including the number of exported and imported
        objects and error details if the migration failed.

        Args:
            migration_id: The unique identifier of the migration job to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/app-migrations/{migrationId}"
            ),
            path_params=[param[str]("migrationId", migration_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMigrationResponse],
            error_mapper=get_migration_error_mapper,
            request_options=request_options,
        )

    async def insight_feedback(
        self,
        *,
        body: OpensearchInsightFeedback202111Request | OpensearchInsightFeedback202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[InsightFeedbackResponse, InsightFeedbackErrorBody]:
        """Submits feedback for an existing insight in an Amazon OpenSearch Service domain. Allows users to provide a
        thumbs up or thumbs down rating and optional text feedback for a specific insight.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/insight-feedback"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchInsightFeedback202111Request | OpensearchInsightFeedback202111RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[InsightFeedbackResponse],
            error_mapper=insight_feedback_error_mapper,
            request_options=request_options,
        )

    async def list_applications(
        self,
        *,
        next_token: str | None = None,
        statuses: list[StatusListApplicationsOrStr] | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]:
        """Lists all OpenSearch applications under your account.

        Args:
            next_token: Value sent with the request.
            statuses: Filters the list of OpenSearch applications by status. Possible values: CREATING, UPDATING,
                DELETING, FAILED, ACTIVE, and DELETED.
            max_results: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/list-applications"
            ),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[list[StatusListApplicationsOrStr] | None]("statuses", statuses),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListApplicationsResponse],
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    async def list_direct_query_data_sources(
        self, *, nexttoken: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListDirectQueryDataSourcesResponse, ListDirectQueryDataSourcesErrorBody]:
        """Lists an inventory of all the direct query data sources that you have configured within Amazon OpenSearch
        Service.

        Args:
            nexttoken: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/directQueryDataSource"
            ),
            query_params=[param[str | None]("nexttoken", nexttoken)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDirectQueryDataSourcesResponse],
            error_mapper=list_direct_query_data_sources_error_mapper,
            request_options=request_options,
        )

    async def list_insights(
        self,
        *,
        body: OpensearchInsights202111Request | OpensearchInsights202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInsightsResponse, ListInsightsErrorBody]:
        """Lists insights for an Amazon OpenSearch Service domain or Amazon Web Services account. Returns a paginated
        list of insights based on the specified entity, filters, time range, and sort order.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/insights"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchInsights202111Request | OpensearchInsights202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInsightsResponse],
            error_mapper=list_insights_error_mapper,
            request_options=request_options,
        )

    async def list_instance_type_details(
        self,
        engine_version: str,
        *,
        domain_name: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        retrieve_azs: bool | None = None,
        instance_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstanceTypeDetailsResponse, ListInstanceTypeDetailsErrorBody]:
        """Lists all instance types and available features for a given OpenSearch or Elasticsearch version.

        Args:
            engine_version: The version of OpenSearch or Elasticsearch, in the format Elasticsearch_X.Y or
                OpenSearch_X.Y. Defaults to the latest version of OpenSearch.
            domain_name: The name of the domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListInstanceTypeDetails operation returns a nextToken, you can include the
                returned nextToken in subsequent ListInstanceTypeDetails operations, which returns results in the next
                page.
            retrieve_azs: An optional parameter that specifies the Availability Zones for the domain.
            instance_type: An optional parameter that lists information for a given instance type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/instanceTypeDetails/{EngineVersion}"
            ),
            path_params=[param[str]("EngineVersion", engine_version)],
            query_params=[
                param[str | None]("domainName", domain_name),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[bool | None]("retrieveAZs", retrieve_azs),
                param[str | None]("instanceType", instance_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInstanceTypeDetailsResponse],
            error_mapper=list_instance_type_details_error_mapper,
            request_options=request_options,
        )

    async def list_migrations(
        self,
        application_id: str,
        *,
        status: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMigrationsResponse, ListMigrationsErrorBody]:
        """Lists migration jobs for an Amazon OpenSearch Service application. You can filter results by migration
        status. Use pagination to ensure that the operation returns quickly and successfully.

        Args:
            application_id: The unique identifier of the OpenSearch application to list migrations for.
            status: Filters the results by migration status. Valid values are PENDING, IN_PROGRESS, SUCCEEDED, and
                FAILED.
            max_results: The maximum number of results to return in a single call.
            next_token: The pagination token from a previous call to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/app-migrations"
            ),
            query_params=[
                param[str]("applicationId", application_id),
                param[str | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMigrationsResponse],
            error_mapper=list_migrations_error_mapper,
            request_options=request_options,
        )

    async def list_versions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListVersionsResponse, ListVersionsErrorBody]:
        """Lists all versions of OpenSearch and Elasticsearch that Amazon OpenSearch Service supports.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListVersions operation returns a nextToken, you can include the returned
                nextToken in subsequent ListVersions operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/versions"
            ),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListVersionsResponse],
            error_mapper=list_versions_error_mapper,
            request_options=request_options,
        )

    async def list_vpc_endpoints2(
        self, *, next_token: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListVpcEndpointsResponse, ListVpcEndpoints2ErrorBody]:
        """Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current Amazon Web Services account and
        Region.

        Args:
            next_token: If your initial ListVpcEndpoints operation returns a nextToken, you can include the returned
                nextToken in subsequent ListVpcEndpoints operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/vpcEndpoints"
            ),
            query_params=[param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListVpcEndpointsResponse],
            error_mapper=list_vpc_endpoints2_error_mapper,
            request_options=request_options,
        )

    async def purchase_reserved_instance_offering(
        self,
        *,
        body: (
            OpensearchPurchaseReservedInstanceOffering202111Request
            | OpensearchPurchaseReservedInstanceOffering202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PurchaseReservedInstanceOfferingResponse, PurchaseReservedInstanceOfferingErrorBody]:
        """Allows you to purchase Amazon OpenSearch Service Reserved Instances.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/purchaseReservedInstanceOffering"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchPurchaseReservedInstanceOffering202111Request
                    | OpensearchPurchaseReservedInstanceOffering202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PurchaseReservedInstanceOfferingResponse],
            error_mapper=purchase_reserved_instance_offering_error_mapper,
            request_options=request_options,
        )

    async def put_default_application_setting(
        self,
        *,
        body: (
            OpensearchDefaultApplicationSetting202111Request
            | OpensearchDefaultApplicationSetting202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutDefaultApplicationSettingResponse, PutDefaultApplicationSettingErrorBody]:
        """Sets the default application to the application with the specified ARN. To remove the default application,
        use the GetDefaultApplicationSetting operation to get the current default and then call the
        PutDefaultApplicationSetting with the current applications ARN and the setAsDefault parameter set to false.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/defaultApplicationSetting"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDefaultApplicationSetting202111Request
                    | OpensearchDefaultApplicationSetting202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutDefaultApplicationSettingResponse],
            error_mapper=put_default_application_setting_error_mapper,
            request_options=request_options,
        )

    async def rollback_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateRollback202111Request
            | OpensearchServiceSoftwareUpdateRollback202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RollbackServiceSoftwareUpdateResponse, RollbackServiceSoftwareUpdateErrorBody]:
        """Rolls back a service software update for a domain to the previous version. For more information, see Service
        software updates in Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/serviceSoftwareUpdate/rollback"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchServiceSoftwareUpdateRollback202111Request
                    | OpensearchServiceSoftwareUpdateRollback202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RollbackServiceSoftwareUpdateResponse],
            error_mapper=rollback_service_software_update_error_mapper,
            request_options=request_options,
        )

    async def start_migration(
        self,
        *,
        body: OpensearchAppMigrations202111Request | OpensearchAppMigrations202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartMigrationResponse, StartMigrationErrorBody]:
        """Initiates a migration job to migrate saved objects from a data source to an Amazon OpenSearch Service
        application workspace. Saved objects include dashboards, visualizations, index patterns, and searches. You can
        specify export filters to control the scope of the migration and a conflict resolution strategy for handling
        existing objects in the target workspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/app-migrations"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchAppMigrations202111Request | OpensearchAppMigrations202111RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartMigrationResponse],
            error_mapper=start_migration_error_mapper,
            request_options=request_options,
        )

    async def start_service_software_update(
        self,
        *,
        body: (
            OpensearchServiceSoftwareUpdateStart202111Request
            | OpensearchServiceSoftwareUpdateStart202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartServiceSoftwareUpdateResponse, StartServiceSoftwareUpdateErrorBody]:
        """Schedules a service software update for an Amazon OpenSearch Service domain. For more information, see
        Service software updates in Amazon OpenSearch Service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/serviceSoftwareUpdate/start"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchServiceSoftwareUpdateStart202111Request
                    | OpensearchServiceSoftwareUpdateStart202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartServiceSoftwareUpdateResponse],
            error_mapper=start_service_software_update_error_mapper,
            request_options=request_options,
        )

    async def update_application(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplication202111RequestUpdateApplication
            | OpensearchApplication202111RequestUpdateApplicationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]:
        """Updates the configuration and settings of an existing OpenSearch application.

        Args:
            id_: The unique identifier for the OpenSearch application to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplication202111RequestUpdateApplication
                    | OpensearchApplication202111RequestUpdateApplicationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateApplicationResponse],
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )

    async def update_direct_query_data_source(
        self,
        data_source_name: str,
        *,
        body: (
            OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource
            | OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDirectQueryDataSourceResponse, UpdateDirectQueryDataSourceErrorBody]:
        """Updates the configuration or properties of an existing direct query data source in Amazon OpenSearch Service.

        Args:
            data_source_name: A unique, user-defined label to identify the data source within your OpenSearch Service
                environment.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/directQueryDataSource/{DataSourceName}"
            ),
            path_params=[param[str]("DataSourceName", data_source_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSource
                    | OpensearchDirectQueryDataSource202111RequestUpdateDirectQueryDataSourceDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDirectQueryDataSourceResponse],
            error_mapper=update_direct_query_data_source_error_mapper,
            request_options=request_options,
        )

    async def update_vpc_endpoint2(
        self,
        *,
        body: OpensearchVpcEndpointsUpdate202111Request | OpensearchVpcEndpointsUpdate202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateVpcEndpointResponse, UpdateVpcEndpoint2ErrorBody]:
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
                "/2021-01-01/opensearch/vpcEndpoints/update"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                OpensearchVpcEndpointsUpdate202111Request | OpensearchVpcEndpointsUpdate202111RequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateVpcEndpointResponse],
            error_mapper=update_vpc_endpoint2_error_mapper,
            request_options=request_options,
        )

    async def upgrade_domain(
        self,
        *,
        body: OpensearchUpgradeDomain202111Request | OpensearchUpgradeDomain202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpgradeDomainResponse, UpgradeDomainErrorBody]:
        """Allows you to either upgrade your Amazon OpenSearch Service domain or perform an upgrade eligibility check to
        a compatible version of OpenSearch or Elasticsearch.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/upgradeDomain"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchUpgradeDomain202111Request | OpensearchUpgradeDomain202111RequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpgradeDomainResponse],
            error_mapper=upgrade_domain_error_mapper,
            request_options=request_options,
        )
