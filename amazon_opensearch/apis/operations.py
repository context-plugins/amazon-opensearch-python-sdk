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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.accept_inbound_connection_error import (
    AcceptInboundConnectionErrorBody,
    accept_inbound_connection_error_mapper,
)
from ..errors.accept_inbound_cross_cluster_search_connection2_error import (
    AcceptInboundCrossClusterSearchConnection2ErrorBody,
    accept_inbound_cross_cluster_search_connection2_error_mapper,
)
from ..errors.attach_data_source_error import AttachDataSourceErrorBody, attach_data_source_error_mapper
from ..errors.batch_get_effective_lifecycle_policy_error import (
    BatchGetEffectiveLifecyclePolicyErrorBody,
    batch_get_effective_lifecycle_policy_error_mapper,
)
from ..errors.batch_get_vpc_endpoint_error import BatchGetVpcEndpointErrorBody, batch_get_vpc_endpoint_error_mapper
from ..errors.describe_data_source_attachment_error import (
    DescribeDataSourceAttachmentErrorBody,
    describe_data_source_attachment_error_mapper,
)
from ..errors.describe_domain_health_error import DescribeDomainHealthErrorBody, describe_domain_health_error_mapper
from ..errors.describe_domain_nodes_error import DescribeDomainNodesErrorBody, describe_domain_nodes_error_mapper
from ..errors.describe_dry_run_progress_error import (
    DescribeDryRunProgressErrorBody,
    describe_dry_run_progress_error_mapper,
)
from ..errors.detach_data_source_error import DetachDataSourceErrorBody, detach_data_source_error_mapper
from ..errors.get_account_settings_error import GetAccountSettingsErrorBody, get_account_settings_error_mapper
from ..errors.get_domain_maintenance_status_error import (
    GetDomainMaintenanceStatusErrorBody,
    get_domain_maintenance_status_error_mapper,
)
from ..errors.get_package_version_history1_error import (
    GetPackageVersionHistory1ErrorBody,
    get_package_version_history1_error_mapper,
)
from ..errors.get_package_version_history_error import (
    GetPackageVersionHistoryErrorBody,
    get_package_version_history_error_mapper,
)
from ..errors.get_policies_stats_error import GetPoliciesStatsErrorBody, get_policies_stats_error_mapper
from ..errors.list_data_source_attachments_error import (
    ListDataSourceAttachmentsErrorBody,
    list_data_source_attachments_error_mapper,
)
from ..errors.list_domain_maintenances_error import (
    ListDomainMaintenancesErrorBody,
    list_domain_maintenances_error_mapper,
)
from ..errors.list_scheduled_actions_error import ListScheduledActionsErrorBody, list_scheduled_actions_error_mapper
from ..errors.reject_inbound_connection_error import (
    RejectInboundConnectionErrorBody,
    reject_inbound_connection_error_mapper,
)
from ..errors.reject_inbound_cross_cluster_search_connection2_error import (
    RejectInboundCrossClusterSearchConnection2ErrorBody,
    reject_inbound_cross_cluster_search_connection2_error_mapper,
)
from ..errors.start_domain_maintenance_error import (
    StartDomainMaintenanceErrorBody,
    start_domain_maintenance_error_mapper,
)
from ..errors.tag_resource_amazon_open_search_service_operations_api_error import (
    TagResourceAmazonOpenSearchServiceOperationsApiErrorBody,
    tag_resource_amazon_open_search_service_operations_api_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_amazon_open_search_service_operations_api_error import (
    UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody,
    untag_resource_amazon_open_search_service_operations_api_error_mapper,
)
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_account_settings_error import UpdateAccountSettingsErrorBody, update_account_settings_error_mapper
from ..errors.update_clone1_error import UpdateClone1ErrorBody, update_clone1_error_mapper
from ..errors.update_clone_error import UpdateCloneErrorBody, update_clone_error_mapper
from ..errors.update_scheduled_action_error import UpdateScheduledActionErrorBody, update_scheduled_action_error_mapper
from ..models.accept_inbound_connection_response import AcceptInboundConnectionResponse
from ..models.accept_inbound_cross_cluster_search_connection_response import (
    AcceptInboundCrossClusterSearchConnectionResponse,
)
from ..models.attach_data_source_response import AttachDataSourceResponse
from ..models.describe_data_source_attachment_response import DescribeDataSourceAttachmentResponse
from ..models.describe_domain_health_response import DescribeDomainHealthResponse
from ..models.describe_domain_nodes_response import DescribeDomainNodesResponse
from ..models.describe_dry_run_progress_response import DescribeDryRunProgressResponse
from ..models.detach_data_source_response import DetachDataSourceResponse
from ..models.enums.action_list_domain_maintenances import ActionListDomainMaintenancesOrStr
from ..models.enums.status_list_domain_maintenances import StatusListDomainMaintenancesOrStr
from ..models.enums.x_amz_target_amazon_open_search_service_operations_api import (
    XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr,
)
from ..models.enums.x_amz_target_batch_get_vpc_endpoint import XAmzTargetBatchGetVpcEndpointOrStr
from ..models.enums.x_amz_target_get_account_settings import XAmzTargetGetAccountSettingsOrStr
from ..models.enums.x_amz_target_get_policies_stats import XAmzTargetGetPoliciesStatsOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_account_settings import XAmzTargetUpdateAccountSettingsOrStr
from ..models.es_domain_clone201511_request import EsDomainClone201511Request, EsDomainClone201511RequestDict
from ..models.es_get_package_version_history_response import EsGetPackageVersionHistoryResponse
from ..models.get_domain_maintenance_status_response import GetDomainMaintenanceStatusResponse
from ..models.get_package_version_history_response import GetPackageVersionHistoryResponse
from ..models.list_data_source_attachments_response import ListDataSourceAttachmentsResponse
from ..models.list_domain_maintenances_response import ListDomainMaintenancesResponse
from ..models.list_scheduled_actions_response import ListScheduledActionsResponse
from ..models.opensearch_application_attach_data_source202111_request import (
    OpensearchApplicationAttachDataSource202111Request,
    OpensearchApplicationAttachDataSource202111RequestDict,
)
from ..models.opensearch_application_describe_data_source_attachment202111_request import (
    OpensearchApplicationDescribeDataSourceAttachment202111Request,
    OpensearchApplicationDescribeDataSourceAttachment202111RequestDict,
)
from ..models.opensearch_application_detach_data_source202111_request import (
    OpensearchApplicationDetachDataSource202111Request,
    OpensearchApplicationDetachDataSource202111RequestDict,
)
from ..models.opensearch_application_list_data_source_attachments202111_request import (
    OpensearchApplicationListDataSourceAttachments202111Request,
    OpensearchApplicationListDataSourceAttachments202111RequestDict,
)
from ..models.opensearch_domain_clone202111_request import (
    OpensearchDomainClone202111Request,
    OpensearchDomainClone202111RequestDict,
)
from ..models.opensearch_domain_domain_maintenance202111_request import (
    OpensearchDomainDomainMaintenance202111Request,
    OpensearchDomainDomainMaintenance202111RequestDict,
)
from ..models.opensearch_domain_scheduled_action_update202111_request import (
    OpensearchDomainScheduledActionUpdate202111Request,
    OpensearchDomainScheduledActionUpdate202111RequestDict,
)
from ..models.osis_tag_resource202211_request import OsisTagResource202211Request, OsisTagResource202211RequestDict
from ..models.osis_untag_resource202211_request import (
    OsisUntagResource202211Request,
    OsisUntagResource202211RequestDict,
)
from ..models.reject_inbound_connection_response import RejectInboundConnectionResponse
from ..models.reject_inbound_cross_cluster_search_connection_response import (
    RejectInboundCrossClusterSearchConnectionResponse,
)
from ..models.start_domain_maintenance_response import StartDomainMaintenanceResponse
from ..models.update_clone_response import UpdateCloneResponse
from ..models.update_scheduled_action_response import UpdateScheduledActionResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def accept_inbound_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> AcceptInboundConnectionResponse:
        """Allows the destination Amazon OpenSearch Service domain owner to accept an inbound cross-cluster search
        connection request. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the inbound connection to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; LimitExceededException; ResourceNotFoundException ``error`` is
                ``DisabledOperationException | RawError``."""
        return unwrap(self._with_raw_response.accept_inbound_connection(connection_id, request_options=request_options))

    def accept_inbound_cross_cluster_search_connection2(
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
            self._with_raw_response.accept_inbound_cross_cluster_search_connection2(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    def attach_data_source(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationAttachDataSource202111Request
            | OpensearchApplicationAttachDataSource202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AttachDataSourceResponse:
        """Attaches a data source to an OpenSearch application. The data source must be an Amazon OpenSearch Service
        domain. If both the application and the data source are active, the attachment completes immediately with a
        status of ATTACHED. Otherwise, the operation returns PENDING and completes the attachment automatically once
        both become active. If the attachment cannot be completed, its status becomes FAILED. This operation is
        idempotent: If the data source is already attached or pending, the operation returns the existing attachment.

        Args:
            id_: The unique identifier or name of the OpenSearch application to attach the data source to. This is the
                same identifier used with UpdateApplication, GetApplication, and DeleteApplication.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException; ResourceNotFoundException
                InternalException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.attach_data_source(id_, body=body, request_options=request_options))

    def batch_get_effective_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of successful and failed retrievals for the OpenSearch Serverless indexes. For more
        information, see Viewing data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_effective_lifecycle_policy(x_amz_target, request_options=request_options)
        )

    def batch_get_vpc_endpoint(
        self, x_amz_target: XAmzTargetBatchGetVpcEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns attributes for one or more VPC endpoints associated with the current account. For more information,
        see Access Amazon OpenSearch Serverless using an interface endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_vpc_endpoint(x_amz_target, request_options=request_options))

    def describe_data_source_attachment(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationDescribeDataSourceAttachment202111Request
            | OpensearchApplicationDescribeDataSourceAttachment202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDataSourceAttachmentResponse:
        """Returns the current status and details of a specific data source attachment for an OpenSearch application.
        Throws a ResourceNotFoundException if no attachment record exists for the specified application and data source
        combination.

        Args:
            id_: The unique identifier or name of the OpenSearch application.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; ResourceNotFoundException InternalException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_data_source_attachment(id_, body=body, request_options=request_options)
        )

    def describe_domain_health(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDomainHealthResponse:
        """Returns information about domain and node health, the standby Availability Zone, number of nodes per
        Availability Zone, and shard count per node.

        Args:
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_domain_health(domain_name, request_options=request_options))

    def describe_domain_nodes(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDomainNodesResponse:
        """Returns information about domain and nodes, including data nodes, master nodes, ultrawarm nodes, Availability
        Zone(s), standby nodes, node configurations, and node states.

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
        return unwrap(self._with_raw_response.describe_domain_nodes(domain_name, request_options=request_options))

    def describe_dry_run_progress(
        self,
        domain_name: str,
        *,
        dry_run_id: str | None = None,
        load_dry_run_config: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDryRunProgressResponse:
        """Describes the progress of a pre-update dry run analysis on an Amazon OpenSearch Service domain. For more
        information, see Determining whether a change will cause a blue/green deployment.

        Args:
            domain_name: The name of the domain.
            dry_run_id: The unique identifier of the dry run.
            load_dry_run_config: Whether to include the configuration of the dry run in the response. The configuration
                specifies the updates that you're planning to make on the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_dry_run_progress(
                domain_name,
                dry_run_id=dry_run_id,
                load_dry_run_config=load_dry_run_config,
                request_options=request_options,
            ),
        )

    def detach_data_source(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationDetachDataSource202111Request
            | OpensearchApplicationDetachDataSource202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DetachDataSourceResponse:
        """Removes a data source from an OpenSearch application. The application must be in the ACTIVE state. This
        operation removes the data source saved object from the application and deletes the attachment record. Throws a
        ConflictException if the specified data source has a PENDING attachment, and a ResourceNotFoundException if the
        data source is not currently attached to the application.

        Args:
            id_: The unique identifier or name of the OpenSearch application to detach the data source from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException; ResourceNotFoundException
                InternalException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.detach_data_source(id_, body=body, request_options=request_options))

    def get_account_settings(
        self, x_amz_target: XAmzTargetGetAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns account-level settings related to OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_account_settings(x_amz_target, request_options=request_options))

    def get_domain_maintenance_status(
        self, domain_name: str, maintenance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDomainMaintenanceStatusResponse:
        """The status of the maintenance action.

        Args:
            domain_name: The name of the domain.
            maintenance_id: The request ID of the maintenance action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_domain_maintenance_status(
                domain_name, maintenance_id, request_options=request_options
            ),
        )

    def get_package_version_history(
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
            self._with_raw_response.get_package_version_history(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def get_package_version_history1(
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
            self._with_raw_response.get_package_version_history1(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def get_policies_stats(
        self, x_amz_target: XAmzTargetGetPoliciesStatsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns statistical information about your OpenSearch Serverless access policies, security configurations,
        and security policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_policies_stats(x_amz_target, request_options=request_options))

    def list_data_source_attachments(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationListDataSourceAttachments202111Request
            | OpensearchApplicationListDataSourceAttachments202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataSourceAttachmentsResponse:
        """Returns a paginated list of all data source attachments for an OpenSearch application, including attachments
        in all states (PENDING, ATTACHED, and FAILED).

        Args:
            id_: The unique identifier or name of the OpenSearch application to list attachments for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; ResourceNotFoundException InternalException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_source_attachments(id_, body=body, request_options=request_options)
        )

    def list_domain_maintenances(
        self,
        domain_name: str,
        *,
        action: ActionListDomainMaintenancesOrStr | None = None,
        status: StatusListDomainMaintenancesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDomainMaintenancesResponse:
        """A list of maintenance actions for the domain.

        Args:
            domain_name: The name of the domain.
            action: The name of the action.
            status: The status of the action.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListDomainMaintenances operation returns a nextToken, include the returned
                nextToken in subsequent ListDomainMaintenances operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_domain_maintenances(
                domain_name,
                action=action,
                status=status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_scheduled_actions(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListScheduledActionsResponse:
        """Retrieves a list of configuration changes that are scheduled for a domain. These changes can be service
        software updates or blue/green Auto-Tune enhancements.

        Args:
            domain_name: The name of the domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListScheduledActions operation returns a nextToken, you can include the returned
                nextToken in subsequent ListScheduledActions operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; InvalidPaginationTokenException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | ResourceNotFoundException |
                InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_scheduled_actions(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def reject_inbound_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> RejectInboundConnectionResponse:
        """Allows the remote Amazon OpenSearch Service domain owner to reject an inbound cross-cluster connection
        request.

        Args:
            connection_id: The unique identifier of the inbound connection to reject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(self._with_raw_response.reject_inbound_connection(connection_id, request_options=request_options))

    def reject_inbound_cross_cluster_search_connection2(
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
            self._with_raw_response.reject_inbound_cross_cluster_search_connection2(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    def start_domain_maintenance(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainDomainMaintenance202111Request | OpensearchDomainDomainMaintenance202111RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartDomainMaintenanceResponse:
        """Starts the node maintenance process on the data node. These processes can include a node reboot, an
        Opensearch or Elasticsearch process restart, or a Dashboard or Kibana restart.

        Args:
            domain_name: The name of the domain.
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
            self._with_raw_response.start_domain_maintenance(domain_name, body=body, request_options=request_options)
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates tags with an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def tag_resource_amazon_open_search_service_operations_api(
        self,
        arn: str,
        *,
        body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Tags an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion
        pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(
            self._with_raw_response.tag_resource_amazon_open_search_service_operations_api(
                arn, body=body, request_options=request_options
            ),
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes a tag or set of tags from an OpenSearch Serverless resource. For more information, see Tagging Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def untag_resource_amazon_open_search_service_operations_api(
        self,
        arn: str,
        *,
        body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon
        OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            self._with_raw_response.untag_resource_amazon_open_search_service_operations_api(
                arn, body=body, request_options=request_options
            ),
        )

    def update_account_settings(
        self, x_amz_target: XAmzTargetUpdateAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Update the OpenSearch Serverless settings for the current Amazon Web Services account. For more information,
        see Managing capacity limits for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ServiceQuotaExceededException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_account_settings(x_amz_target, request_options=request_options))

    def update_clone(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainClone202111Request | OpensearchDomainClone202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCloneResponse:
        """Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search
        traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change
        the retention period. Specify exactly one of TrafficSplitOptions, CutoverOptions, or RetentionOptions in each
        request.

        Args:
            domain_name: The name of the domain that has a cloned blue/green upgrade in progress.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(self._with_raw_response.update_clone(domain_name, body=body, request_options=request_options))

    def update_clone1(
        self,
        domain_name: str,
        *,
        body: EsDomainClone201511Request | EsDomainClone201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCloneResponse:
        """Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search
        traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change
        the retention period. Specify exactly one of TrafficSplitOptions, CutoverOptions, or RetentionOptions in each
        request.

        Args:
            domain_name: The name of the domain that has a cloned blue/green upgrade in progress.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(self._with_raw_response.update_clone1(domain_name, body=body, request_options=request_options))

    def update_scheduled_action(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainScheduledActionUpdate202111Request
            | OpensearchDomainScheduledActionUpdate202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateScheduledActionResponse:
        """Reschedules a planned domain configuration change for a later time. This change can be a scheduled service
        software update or a blue/green Auto-Tune enhancement.

        Args:
            domain_name: The name of the domain to reschedule an action for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ConflictException; LimitExceededException;
                ResourceNotFoundException; SlotNotAvailableException InternalException ``error`` is ``BaseExceptionModel
                | ConflictException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.update_scheduled_action(domain_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def accept_inbound_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AcceptInboundConnectionResponse:
        """Allows the destination Amazon OpenSearch Service domain owner to accept an inbound cross-cluster search
        connection request. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the inbound connection to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; LimitExceededException; ResourceNotFoundException ``error`` is
                ``DisabledOperationException | RawError``."""
        return unwrap(
            await self._with_raw_response.accept_inbound_connection(connection_id, request_options=request_options)
        )

    async def accept_inbound_cross_cluster_search_connection2(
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
            await self._with_raw_response.accept_inbound_cross_cluster_search_connection2(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    async def attach_data_source(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationAttachDataSource202111Request
            | OpensearchApplicationAttachDataSource202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AttachDataSourceResponse:
        """Attaches a data source to an OpenSearch application. The data source must be an Amazon OpenSearch Service
        domain. If both the application and the data source are active, the attachment completes immediately with a
        status of ATTACHED. Otherwise, the operation returns PENDING and completes the attachment automatically once
        both become active. If the attachment cannot be completed, its status becomes FAILED. This operation is
        idempotent: If the data source is already attached or pending, the operation returns the existing attachment.

        Args:
            id_: The unique identifier or name of the OpenSearch application to attach the data source to. This is the
                same identifier used with UpdateApplication, GetApplication, and DeleteApplication.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException; ResourceNotFoundException
                InternalException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.attach_data_source(id_, body=body, request_options=request_options))

    async def batch_get_effective_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of successful and failed retrievals for the OpenSearch Serverless indexes. For more
        information, see Viewing data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_effective_lifecycle_policy(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_get_vpc_endpoint(
        self,
        x_amz_target: XAmzTargetBatchGetVpcEndpointOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns attributes for one or more VPC endpoints associated with the current account. For more information,
        see Access Amazon OpenSearch Serverless using an interface endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_vpc_endpoint(x_amz_target, request_options=request_options)
        )

    async def describe_data_source_attachment(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationDescribeDataSourceAttachment202111Request
            | OpensearchApplicationDescribeDataSourceAttachment202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDataSourceAttachmentResponse:
        """Returns the current status and details of a specific data source attachment for an OpenSearch application.
        Throws a ResourceNotFoundException if no attachment record exists for the specified application and data source
        combination.

        Args:
            id_: The unique identifier or name of the OpenSearch application.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; ResourceNotFoundException InternalException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_data_source_attachment(
                id_, body=body, request_options=request_options
            ),
        )

    async def describe_domain_health(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDomainHealthResponse:
        """Returns information about domain and node health, the standby Availability Zone, number of nodes per
        Availability Zone, and shard count per node.

        Args:
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_domain_health(domain_name, request_options=request_options)
        )

    async def describe_domain_nodes(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDomainNodesResponse:
        """Returns information about domain and nodes, including data nodes, master nodes, ultrawarm nodes, Availability
        Zone(s), standby nodes, node configurations, and node states.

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
        return unwrap(await self._with_raw_response.describe_domain_nodes(domain_name, request_options=request_options))

    async def describe_dry_run_progress(
        self,
        domain_name: str,
        *,
        dry_run_id: str | None = None,
        load_dry_run_config: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDryRunProgressResponse:
        """Describes the progress of a pre-update dry run analysis on an Amazon OpenSearch Service domain. For more
        information, see Determining whether a change will cause a blue/green deployment.

        Args:
            domain_name: The name of the domain.
            dry_run_id: The unique identifier of the dry run.
            load_dry_run_config: Whether to include the configuration of the dry run in the response. The configuration
                specifies the updates that you're planning to make on the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_dry_run_progress(
                domain_name,
                dry_run_id=dry_run_id,
                load_dry_run_config=load_dry_run_config,
                request_options=request_options,
            ),
        )

    async def detach_data_source(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationDetachDataSource202111Request
            | OpensearchApplicationDetachDataSource202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DetachDataSourceResponse:
        """Removes a data source from an OpenSearch application. The application must be in the ACTIVE state. This
        operation removes the data source saved object from the application and deletes the attachment record. Throws a
        ConflictException if the specified data source has a PENDING attachment, and a ResourceNotFoundException if the
        data source is not currently attached to the application.

        Args:
            id_: The unique identifier or name of the OpenSearch application to detach the data source from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DisabledOperationException; ResourceNotFoundException
                InternalException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ConflictException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.detach_data_source(id_, body=body, request_options=request_options))

    async def get_account_settings(
        self,
        x_amz_target: XAmzTargetGetAccountSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns account-level settings related to OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_account_settings(x_amz_target, request_options=request_options))

    async def get_domain_maintenance_status(
        self, domain_name: str, maintenance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDomainMaintenanceStatusResponse:
        """The status of the maintenance action.

        Args:
            domain_name: The name of the domain.
            maintenance_id: The request ID of the maintenance action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_domain_maintenance_status(
                domain_name, maintenance_id, request_options=request_options
            ),
        )

    async def get_package_version_history(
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
            await self._with_raw_response.get_package_version_history(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def get_package_version_history1(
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
            await self._with_raw_response.get_package_version_history1(
                package_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def get_policies_stats(
        self, x_amz_target: XAmzTargetGetPoliciesStatsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns statistical information about your OpenSearch Serverless access policies, security configurations,
        and security policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_policies_stats(x_amz_target, request_options=request_options))

    async def list_data_source_attachments(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationListDataSourceAttachments202111Request
            | OpensearchApplicationListDataSourceAttachments202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataSourceAttachmentsResponse:
        """Returns a paginated list of all data source attachments for an OpenSearch application, including attachments
        in all states (PENDING, ATTACHED, and FAILED).

        Args:
            id_: The unique identifier or name of the OpenSearch application to list attachments for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; ResourceNotFoundException InternalException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_source_attachments(id_, body=body, request_options=request_options)
        )

    async def list_domain_maintenances(
        self,
        domain_name: str,
        *,
        action: ActionListDomainMaintenancesOrStr | None = None,
        status: StatusListDomainMaintenancesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDomainMaintenancesResponse:
        """A list of maintenance actions for the domain.

        Args:
            domain_name: The name of the domain.
            action: The name of the action.
            status: The status of the action.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListDomainMaintenances operation returns a nextToken, include the returned
                nextToken in subsequent ListDomainMaintenances operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException DisabledOperationException; ResourceNotFoundException
                InternalException ``error`` is ``BaseExceptionModel | DisabledOperationException | InternalException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_domain_maintenances(
                domain_name,
                action=action,
                status=status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_scheduled_actions(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListScheduledActionsResponse:
        """Retrieves a list of configuration changes that are scheduled for a domain. These changes can be service
        software updates or blue/green Auto-Tune enhancements.

        Args:
            domain_name: The name of the domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListScheduledActions operation returns a nextToken, you can include the returned
                nextToken in subsequent ListScheduledActions operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; InvalidPaginationTokenException; ValidationException InternalException
                ResourceNotFoundException ``error`` is ``BaseExceptionModel | ResourceNotFoundException |
                InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_scheduled_actions(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def reject_inbound_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RejectInboundConnectionResponse:
        """Allows the remote Amazon OpenSearch Service domain owner to reject an inbound cross-cluster connection
        request.

        Args:
            connection_id: The unique identifier of the inbound connection to reject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException ``error`` is ``DisabledOperationException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.reject_inbound_connection(connection_id, request_options=request_options)
        )

    async def reject_inbound_cross_cluster_search_connection2(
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
            await self._with_raw_response.reject_inbound_cross_cluster_search_connection2(
                cross_cluster_search_connection_id, request_options=request_options
            ),
        )

    async def start_domain_maintenance(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainDomainMaintenance202111Request | OpensearchDomainDomainMaintenance202111RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartDomainMaintenanceResponse:
        """Starts the node maintenance process on the data node. These processes can include a node reboot, an
        Opensearch or Elasticsearch process restart, or a Dashboard or Kibana restart.

        Args:
            domain_name: The name of the domain.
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
            await self._with_raw_response.start_domain_maintenance(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates tags with an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def tag_resource_amazon_open_search_service_operations_api(
        self,
        arn: str,
        *,
        body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Tags an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion
        pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException; LimitExceededException InternalException
                ResourceNotFoundException ValidationException ``error`` is ``OsisValidationException |
                OsisAccessDeniedException | OsisResourceNotFoundException | OsisDisabledOperationException |
                OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource_amazon_open_search_service_operations_api(
                arn, body=body, request_options=request_options
            ),
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes a tag or set of tags from an OpenSearch Serverless resource. For more information, see Tagging Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def untag_resource_amazon_open_search_service_operations_api(
        self,
        arn: str,
        *,
        body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon
        OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DisabledOperationException InternalException ResourceNotFoundException
                ValidationException ``error`` is ``OsisValidationException | OsisAccessDeniedException |
                OsisResourceNotFoundException | OsisDisabledOperationException | OsisInternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource_amazon_open_search_service_operations_api(
                arn, body=body, request_options=request_options
            ),
        )

    async def update_account_settings(
        self,
        x_amz_target: XAmzTargetUpdateAccountSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Update the OpenSearch Serverless settings for the current Amazon Web Services account. For more information,
        see Managing capacity limits for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ServiceQuotaExceededException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_account_settings(x_amz_target, request_options=request_options)
        )

    async def update_clone(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainClone202111Request | OpensearchDomainClone202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCloneResponse:
        """Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search
        traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change
        the retention period. Specify exactly one of TrafficSplitOptions, CutoverOptions, or RetentionOptions in each
        request.

        Args:
            domain_name: The name of the domain that has a cloned blue/green upgrade in progress.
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
            await self._with_raw_response.update_clone(domain_name, body=body, request_options=request_options)
        )

    async def update_clone1(
        self,
        domain_name: str,
        *,
        body: EsDomainClone201511Request | EsDomainClone201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCloneResponse:
        """Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search
        traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change
        the retention period. Specify exactly one of TrafficSplitOptions, CutoverOptions, or RetentionOptions in each
        request.

        Args:
            domain_name: The name of the domain that has a cloned blue/green upgrade in progress.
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
            await self._with_raw_response.update_clone1(domain_name, body=body, request_options=request_options)
        )

    async def update_scheduled_action(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainScheduledActionUpdate202111Request
            | OpensearchDomainScheduledActionUpdate202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateScheduledActionResponse:
        """Reschedules a planned domain configuration change for a later time. This change can be a scheduled service
        software update or a blue/green Auto-Tune enhancement.

        Args:
            domain_name: The name of the domain to reschedule an action for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BaseException; ValidationException ConflictException; LimitExceededException;
                ResourceNotFoundException; SlotNotAvailableException InternalException ``error`` is ``BaseExceptionModel
                | ConflictException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_scheduled_action(
                domain_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_inbound_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AcceptInboundConnectionResponse, AcceptInboundConnectionErrorBody]:
        """Allows the destination Amazon OpenSearch Service domain owner to accept an inbound cross-cluster search
        connection request. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the inbound connection to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}/accept"
            ),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AcceptInboundConnectionResponse],
            error_mapper=accept_inbound_connection_error_mapper,
            request_options=request_options,
        )

    def accept_inbound_cross_cluster_search_connection2(
        self, cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        AcceptInboundCrossClusterSearchConnectionResponse, AcceptInboundCrossClusterSearchConnection2ErrorBody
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
            error_mapper=accept_inbound_cross_cluster_search_connection2_error_mapper,
            request_options=request_options,
        )

    def attach_data_source(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationAttachDataSource202111Request
            | OpensearchApplicationAttachDataSource202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AttachDataSourceResponse, AttachDataSourceErrorBody]:
        """Attaches a data source to an OpenSearch application. The data source must be an Amazon OpenSearch Service
        domain. If both the application and the data source are active, the attachment completes immediately with a
        status of ATTACHED. Otherwise, the operation returns PENDING and completes the attachment automatically once
        both become active. If the attachment cannot be completed, its status becomes FAILED. This operation is
        idempotent: If the data source is already attached or pending, the operation returns the existing attachment.

        Args:
            id_: The unique identifier or name of the OpenSearch application to attach the data source to. This is the
                same identifier used with UpdateApplication, GetApplication, and DeleteApplication.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}/attachDataSource"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplicationAttachDataSource202111Request
                    | OpensearchApplicationAttachDataSource202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AttachDataSourceResponse],
            error_mapper=attach_data_source_error_mapper,
            request_options=request_options,
        )

    def batch_get_effective_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetEffectiveLifecyclePolicyErrorBody]:
        """Returns a list of successful and failed retrievals for the OpenSearch Serverless indexes. For more
        information, see Viewing data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetEffectiveLifecyclePolicy"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_effective_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def batch_get_vpc_endpoint(
        self, x_amz_target: XAmzTargetBatchGetVpcEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetVpcEndpointErrorBody]:
        """Returns attributes for one or more VPC endpoints associated with the current account. For more information,
        see Access Amazon OpenSearch Serverless using an interface endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetVpcEndpoint"),
            headers=[
                param[XAmzTargetBatchGetVpcEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_vpc_endpoint_error_mapper,
            request_options=request_options,
        )

    def describe_data_source_attachment(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationDescribeDataSourceAttachment202111Request
            | OpensearchApplicationDescribeDataSourceAttachment202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDataSourceAttachmentResponse, DescribeDataSourceAttachmentErrorBody]:
        """Returns the current status and details of a specific data source attachment for an OpenSearch application.
        Throws a ResourceNotFoundException if no attachment record exists for the specified application and data source
        combination.

        Args:
            id_: The unique identifier or name of the OpenSearch application.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}/describeDataSourceAttachment"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplicationDescribeDataSourceAttachment202111Request
                    | OpensearchApplicationDescribeDataSourceAttachment202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDataSourceAttachmentResponse],
            error_mapper=describe_data_source_attachment_error_mapper,
            request_options=request_options,
        )

    def describe_domain_health(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainHealthResponse, DescribeDomainHealthErrorBody]:
        """Returns information about domain and node health, the standby Availability Zone, number of nodes per
        Availability Zone, and shard count per node.

        Args:
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/health"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainHealthResponse],
            error_mapper=describe_domain_health_error_mapper,
            request_options=request_options,
        )

    def describe_domain_nodes(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainNodesResponse, DescribeDomainNodesErrorBody]:
        """Returns information about domain and nodes, including data nodes, master nodes, ultrawarm nodes, Availability
        Zone(s), standby nodes, node configurations, and node states.

        Args:
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/nodes"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainNodesResponse],
            error_mapper=describe_domain_nodes_error_mapper,
            request_options=request_options,
        )

    def describe_dry_run_progress(
        self,
        domain_name: str,
        *,
        dry_run_id: str | None = None,
        load_dry_run_config: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDryRunProgressResponse, DescribeDryRunProgressErrorBody]:
        """Describes the progress of a pre-update dry run analysis on an Amazon OpenSearch Service domain. For more
        information, see Determining whether a change will cause a blue/green deployment.

        Args:
            domain_name: The name of the domain.
            dry_run_id: The unique identifier of the dry run.
            load_dry_run_config: Whether to include the configuration of the dry run in the response. The configuration
                specifies the updates that you're planning to make on the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dryRun"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[
                param[str | None]("dryRunId", dry_run_id),
                param[bool | None]("loadDryRunConfig", load_dry_run_config),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDryRunProgressResponse],
            error_mapper=describe_dry_run_progress_error_mapper,
            request_options=request_options,
        )

    def detach_data_source(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationDetachDataSource202111Request
            | OpensearchApplicationDetachDataSource202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DetachDataSourceResponse, DetachDataSourceErrorBody]:
        """Removes a data source from an OpenSearch application. The application must be in the ACTIVE state. This
        operation removes the data source saved object from the application and deletes the attachment record. Throws a
        ConflictException if the specified data source has a PENDING attachment, and a ResourceNotFoundException if the
        data source is not currently attached to the application.

        Args:
            id_: The unique identifier or name of the OpenSearch application to detach the data source from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}/detachDataSource"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplicationDetachDataSource202111Request
                    | OpensearchApplicationDetachDataSource202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DetachDataSourceResponse],
            error_mapper=detach_data_source_error_mapper,
            request_options=request_options,
        )

    def get_account_settings(
        self, x_amz_target: XAmzTargetGetAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetAccountSettingsErrorBody]:
        """Returns account-level settings related to OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAccountSettings"),
            headers=[
                param[XAmzTargetGetAccountSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_account_settings_error_mapper,
            request_options=request_options,
        )

    def get_domain_maintenance_status(
        self, domain_name: str, maintenance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainMaintenanceStatusResponse, GetDomainMaintenanceStatusErrorBody]:
        """The status of the maintenance action.

        Args:
            domain_name: The name of the domain.
            maintenance_id: The request ID of the maintenance action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/domainMaintenance"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str]("maintenanceId", maintenance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDomainMaintenanceStatusResponse],
            error_mapper=get_domain_maintenance_status_error_mapper,
            request_options=request_options,
        )

    def get_package_version_history(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPackageVersionHistoryResponse, GetPackageVersionHistoryErrorBody]:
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
            error_mapper=get_package_version_history_error_mapper,
            request_options=request_options,
        )

    def get_package_version_history1(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EsGetPackageVersionHistoryResponse, GetPackageVersionHistory1ErrorBody]:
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
            error_mapper=get_package_version_history1_error_mapper,
            request_options=request_options,
        )

    def get_policies_stats(
        self, x_amz_target: XAmzTargetGetPoliciesStatsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPoliciesStatsErrorBody]:
        """Returns statistical information about your OpenSearch Serverless access policies, security configurations,
        and security policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPoliciesStats"),
            headers=[
                param[XAmzTargetGetPoliciesStatsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_policies_stats_error_mapper,
            request_options=request_options,
        )

    def list_data_source_attachments(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationListDataSourceAttachments202111Request
            | OpensearchApplicationListDataSourceAttachments202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSourceAttachmentsResponse, ListDataSourceAttachmentsErrorBody]:
        """Returns a paginated list of all data source attachments for an OpenSearch application, including attachments
        in all states (PENDING, ATTACHED, and FAILED).

        Args:
            id_: The unique identifier or name of the OpenSearch application to list attachments for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}/listDataSourceAttachments"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplicationListDataSourceAttachments202111Request
                    | OpensearchApplicationListDataSourceAttachments202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataSourceAttachmentsResponse],
            error_mapper=list_data_source_attachments_error_mapper,
            request_options=request_options,
        )

    def list_domain_maintenances(
        self,
        domain_name: str,
        *,
        action: ActionListDomainMaintenancesOrStr | None = None,
        status: StatusListDomainMaintenancesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainMaintenancesResponse, ListDomainMaintenancesErrorBody]:
        """A list of maintenance actions for the domain.

        Args:
            domain_name: The name of the domain.
            action: The name of the action.
            status: The status of the action.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListDomainMaintenances operation returns a nextToken, include the returned
                nextToken in subsequent ListDomainMaintenances operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/domainMaintenances"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[
                param[ActionListDomainMaintenancesOrStr | None]("action", action),
                param[StatusListDomainMaintenancesOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDomainMaintenancesResponse],
            error_mapper=list_domain_maintenances_error_mapper,
            request_options=request_options,
        )

    def list_scheduled_actions(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListScheduledActionsResponse, ListScheduledActionsErrorBody]:
        """Retrieves a list of configuration changes that are scheduled for a domain. These changes can be service
        software updates or blue/green Auto-Tune enhancements.

        Args:
            domain_name: The name of the domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListScheduledActions operation returns a nextToken, you can include the returned
                nextToken in subsequent ListScheduledActions operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/scheduledActions"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListScheduledActionsResponse],
            error_mapper=list_scheduled_actions_error_mapper,
            request_options=request_options,
        )

    def reject_inbound_connection(
        self, connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RejectInboundConnectionResponse, RejectInboundConnectionErrorBody]:
        """Allows the remote Amazon OpenSearch Service domain owner to reject an inbound cross-cluster connection
        request.

        Args:
            connection_id: The unique identifier of the inbound connection to reject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}/reject"
            ),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RejectInboundConnectionResponse],
            error_mapper=reject_inbound_connection_error_mapper,
            request_options=request_options,
        )

    def reject_inbound_cross_cluster_search_connection2(
        self, cross_cluster_search_connection_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        RejectInboundCrossClusterSearchConnectionResponse, RejectInboundCrossClusterSearchConnection2ErrorBody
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
            error_mapper=reject_inbound_cross_cluster_search_connection2_error_mapper,
            request_options=request_options,
        )

    def start_domain_maintenance(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainDomainMaintenance202111Request | OpensearchDomainDomainMaintenance202111RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDomainMaintenanceResponse, StartDomainMaintenanceErrorBody]:
        """Starts the node maintenance process on the data node. These processes can include a node reboot, an
        Opensearch or Elasticsearch process restart, or a Dashboard or Kibana restart.

        Args:
            domain_name: The name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/domainMaintenance"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainDomainMaintenance202111Request
                    | OpensearchDomainDomainMaintenance202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartDomainMaintenanceResponse],
            error_mapper=start_domain_maintenance_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates tags with an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource_amazon_open_search_service_operations_api(
        self,
        arn: str,
        *,
        body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAmazonOpenSearchServiceOperationsApiErrorBody]:
        """Tags an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion
        pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/tagResource"),
            query_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisTagResource202211Request | OsisTagResource202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_amazon_open_search_service_operations_api_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes a tag or set of tags from an OpenSearch Serverless resource. For more information, see Tagging Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource_amazon_open_search_service_operations_api(
        self,
        arn: str,
        *,
        body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody]:
        """Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon
        OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/untagResource"),
            query_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_amazon_open_search_service_operations_api_error_mapper,
            request_options=request_options,
        )

    def update_account_settings(
        self, x_amz_target: XAmzTargetUpdateAccountSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateAccountSettingsErrorBody]:
        """Update the OpenSearch Serverless settings for the current Amazon Web Services account. For more information,
        see Managing capacity limits for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAccountSettings"),
            headers=[
                param[XAmzTargetUpdateAccountSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_account_settings_error_mapper,
            request_options=request_options,
        )

    def update_clone(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainClone202111Request | OpensearchDomainClone202111RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCloneResponse, UpdateCloneErrorBody]:
        """Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search
        traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change
        the retention period. Specify exactly one of TrafficSplitOptions, CutoverOptions, or RetentionOptions in each
        request.

        Args:
            domain_name: The name of the domain that has a cloned blue/green upgrade in progress.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/clone"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchDomainClone202111Request | OpensearchDomainClone202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCloneResponse],
            error_mapper=update_clone_error_mapper,
            request_options=request_options,
        )

    def update_clone1(
        self,
        domain_name: str,
        *,
        body: EsDomainClone201511Request | EsDomainClone201511RequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCloneResponse, UpdateClone1ErrorBody]:
        """Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search
        traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change
        the retention period. Specify exactly one of TrafficSplitOptions, CutoverOptions, or RetentionOptions in each
        request.

        Args:
            domain_name: The name of the domain that has a cloned blue/green upgrade in progress.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/clone"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsDomainClone201511Request | EsDomainClone201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCloneResponse],
            error_mapper=update_clone1_error_mapper,
            request_options=request_options,
        )

    def update_scheduled_action(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainScheduledActionUpdate202111Request
            | OpensearchDomainScheduledActionUpdate202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateScheduledActionResponse, UpdateScheduledActionErrorBody]:
        """Reschedules a planned domain configuration change for a later time. This change can be a scheduled service
        software update or a blue/green Auto-Tune enhancement.

        Args:
            domain_name: The name of the domain to reschedule an action for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/scheduledAction/update"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainScheduledActionUpdate202111Request
                    | OpensearchDomainScheduledActionUpdate202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateScheduledActionResponse],
            error_mapper=update_scheduled_action_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_inbound_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AcceptInboundConnectionResponse, AcceptInboundConnectionErrorBody]:
        """Allows the destination Amazon OpenSearch Service domain owner to accept an inbound cross-cluster search
        connection request. For more information, see Cross-cluster search for Amazon OpenSearch Service.

        Args:
            connection_id: The ID of the inbound connection to accept.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}/accept"
            ),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AcceptInboundConnectionResponse],
            error_mapper=accept_inbound_connection_error_mapper,
            request_options=request_options,
        )

    async def accept_inbound_cross_cluster_search_connection2(
        self, cross_cluster_search_connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        AcceptInboundCrossClusterSearchConnectionResponse, AcceptInboundCrossClusterSearchConnection2ErrorBody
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
            error_mapper=accept_inbound_cross_cluster_search_connection2_error_mapper,
            request_options=request_options,
        )

    async def attach_data_source(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationAttachDataSource202111Request
            | OpensearchApplicationAttachDataSource202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AttachDataSourceResponse, AttachDataSourceErrorBody]:
        """Attaches a data source to an OpenSearch application. The data source must be an Amazon OpenSearch Service
        domain. If both the application and the data source are active, the attachment completes immediately with a
        status of ATTACHED. Otherwise, the operation returns PENDING and completes the attachment automatically once
        both become active. If the attachment cannot be completed, its status becomes FAILED. This operation is
        idempotent: If the data source is already attached or pending, the operation returns the existing attachment.

        Args:
            id_: The unique identifier or name of the OpenSearch application to attach the data source to. This is the
                same identifier used with UpdateApplication, GetApplication, and DeleteApplication.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}/attachDataSource"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplicationAttachDataSource202111Request
                    | OpensearchApplicationAttachDataSource202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AttachDataSourceResponse],
            error_mapper=attach_data_source_error_mapper,
            request_options=request_options,
        )

    async def batch_get_effective_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetEffectiveLifecyclePolicyErrorBody]:
        """Returns a list of successful and failed retrievals for the OpenSearch Serverless indexes. For more
        information, see Viewing data lifecycle policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetEffectiveLifecyclePolicy"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_effective_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def batch_get_vpc_endpoint(
        self,
        x_amz_target: XAmzTargetBatchGetVpcEndpointOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetVpcEndpointErrorBody]:
        """Returns attributes for one or more VPC endpoints associated with the current account. For more information,
        see Access Amazon OpenSearch Serverless using an interface endpoint.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetVpcEndpoint"),
            headers=[
                param[XAmzTargetBatchGetVpcEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_vpc_endpoint_error_mapper,
            request_options=request_options,
        )

    async def describe_data_source_attachment(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationDescribeDataSourceAttachment202111Request
            | OpensearchApplicationDescribeDataSourceAttachment202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDataSourceAttachmentResponse, DescribeDataSourceAttachmentErrorBody]:
        """Returns the current status and details of a specific data source attachment for an OpenSearch application.
        Throws a ResourceNotFoundException if no attachment record exists for the specified application and data source
        combination.

        Args:
            id_: The unique identifier or name of the OpenSearch application.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}/describeDataSourceAttachment"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplicationDescribeDataSourceAttachment202111Request
                    | OpensearchApplicationDescribeDataSourceAttachment202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDataSourceAttachmentResponse],
            error_mapper=describe_data_source_attachment_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_health(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainHealthResponse, DescribeDomainHealthErrorBody]:
        """Returns information about domain and node health, the standby Availability Zone, number of nodes per
        Availability Zone, and shard count per node.

        Args:
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/health"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainHealthResponse],
            error_mapper=describe_domain_health_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_nodes(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainNodesResponse, DescribeDomainNodesErrorBody]:
        """Returns information about domain and nodes, including data nodes, master nodes, ultrawarm nodes, Availability
        Zone(s), standby nodes, node configurations, and node states.

        Args:
            domain_name: The name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/nodes"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainNodesResponse],
            error_mapper=describe_domain_nodes_error_mapper,
            request_options=request_options,
        )

    async def describe_dry_run_progress(
        self,
        domain_name: str,
        *,
        dry_run_id: str | None = None,
        load_dry_run_config: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDryRunProgressResponse, DescribeDryRunProgressErrorBody]:
        """Describes the progress of a pre-update dry run analysis on an Amazon OpenSearch Service domain. For more
        information, see Determining whether a change will cause a blue/green deployment.

        Args:
            domain_name: The name of the domain.
            dry_run_id: The unique identifier of the dry run.
            load_dry_run_config: Whether to include the configuration of the dry run in the response. The configuration
                specifies the updates that you're planning to make on the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/dryRun"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[
                param[str | None]("dryRunId", dry_run_id),
                param[bool | None]("loadDryRunConfig", load_dry_run_config),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDryRunProgressResponse],
            error_mapper=describe_dry_run_progress_error_mapper,
            request_options=request_options,
        )

    async def detach_data_source(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationDetachDataSource202111Request
            | OpensearchApplicationDetachDataSource202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DetachDataSourceResponse, DetachDataSourceErrorBody]:
        """Removes a data source from an OpenSearch application. The application must be in the ACTIVE state. This
        operation removes the data source saved object from the application and deletes the attachment record. Throws a
        ConflictException if the specified data source has a PENDING attachment, and a ResourceNotFoundException if the
        data source is not currently attached to the application.

        Args:
            id_: The unique identifier or name of the OpenSearch application to detach the data source from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}/detachDataSource"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplicationDetachDataSource202111Request
                    | OpensearchApplicationDetachDataSource202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DetachDataSourceResponse],
            error_mapper=detach_data_source_error_mapper,
            request_options=request_options,
        )

    async def get_account_settings(
        self,
        x_amz_target: XAmzTargetGetAccountSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAccountSettingsErrorBody]:
        """Returns account-level settings related to OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAccountSettings"),
            headers=[
                param[XAmzTargetGetAccountSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_account_settings_error_mapper,
            request_options=request_options,
        )

    async def get_domain_maintenance_status(
        self, domain_name: str, maintenance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainMaintenanceStatusResponse, GetDomainMaintenanceStatusErrorBody]:
        """The status of the maintenance action.

        Args:
            domain_name: The name of the domain.
            maintenance_id: The request ID of the maintenance action.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/domainMaintenance"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str]("maintenanceId", maintenance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDomainMaintenanceStatusResponse],
            error_mapper=get_domain_maintenance_status_error_mapper,
            request_options=request_options,
        )

    async def get_package_version_history(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPackageVersionHistoryResponse, GetPackageVersionHistoryErrorBody]:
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
            error_mapper=get_package_version_history_error_mapper,
            request_options=request_options,
        )

    async def get_package_version_history1(
        self,
        package_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EsGetPackageVersionHistoryResponse, GetPackageVersionHistory1ErrorBody]:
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
            error_mapper=get_package_version_history1_error_mapper,
            request_options=request_options,
        )

    async def get_policies_stats(
        self, x_amz_target: XAmzTargetGetPoliciesStatsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPoliciesStatsErrorBody]:
        """Returns statistical information about your OpenSearch Serverless access policies, security configurations,
        and security policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPoliciesStats"),
            headers=[
                param[XAmzTargetGetPoliciesStatsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_policies_stats_error_mapper,
            request_options=request_options,
        )

    async def list_data_source_attachments(
        self,
        id_: str,
        *,
        body: (
            OpensearchApplicationListDataSourceAttachments202111Request
            | OpensearchApplicationListDataSourceAttachments202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataSourceAttachmentsResponse, ListDataSourceAttachmentsErrorBody]:
        """Returns a paginated list of all data source attachments for an OpenSearch application, including attachments
        in all states (PENDING, ATTACHED, and FAILED).

        Args:
            id_: The unique identifier or name of the OpenSearch application to list attachments for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/application/{id}/listDataSourceAttachments"
            ),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchApplicationListDataSourceAttachments202111Request
                    | OpensearchApplicationListDataSourceAttachments202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataSourceAttachmentsResponse],
            error_mapper=list_data_source_attachments_error_mapper,
            request_options=request_options,
        )

    async def list_domain_maintenances(
        self,
        domain_name: str,
        *,
        action: ActionListDomainMaintenancesOrStr | None = None,
        status: StatusListDomainMaintenancesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainMaintenancesResponse, ListDomainMaintenancesErrorBody]:
        """A list of maintenance actions for the domain.

        Args:
            domain_name: The name of the domain.
            action: The name of the action.
            status: The status of the action.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListDomainMaintenances operation returns a nextToken, include the returned
                nextToken in subsequent ListDomainMaintenances operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/domainMaintenances"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[
                param[ActionListDomainMaintenancesOrStr | None]("action", action),
                param[StatusListDomainMaintenancesOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDomainMaintenancesResponse],
            error_mapper=list_domain_maintenances_error_mapper,
            request_options=request_options,
        )

    async def list_scheduled_actions(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListScheduledActionsResponse, ListScheduledActionsErrorBody]:
        """Retrieves a list of configuration changes that are scheduled for a domain. These changes can be service
        software updates or blue/green Auto-Tune enhancements.

        Args:
            domain_name: The name of the domain.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to get the next page of results.
            next_token: If your initial ListScheduledActions operation returns a nextToken, you can include the returned
                nextToken in subsequent ListScheduledActions operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/scheduledActions"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListScheduledActionsResponse],
            error_mapper=list_scheduled_actions_error_mapper,
            request_options=request_options,
        )

    async def reject_inbound_connection(
        self, connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RejectInboundConnectionResponse, RejectInboundConnectionErrorBody]:
        """Allows the remote Amazon OpenSearch Service domain owner to reject an inbound cross-cluster connection
        request.

        Args:
            connection_id: The unique identifier of the inbound connection to reject.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/cc/inboundConnection/{ConnectionId}/reject"
            ),
            path_params=[param[str]("ConnectionId", connection_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RejectInboundConnectionResponse],
            error_mapper=reject_inbound_connection_error_mapper,
            request_options=request_options,
        )

    async def reject_inbound_cross_cluster_search_connection2(
        self, cross_cluster_search_connection_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        RejectInboundCrossClusterSearchConnectionResponse, RejectInboundCrossClusterSearchConnection2ErrorBody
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
            error_mapper=reject_inbound_cross_cluster_search_connection2_error_mapper,
            request_options=request_options,
        )

    async def start_domain_maintenance(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainDomainMaintenance202111Request | OpensearchDomainDomainMaintenance202111RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDomainMaintenanceResponse, StartDomainMaintenanceErrorBody]:
        """Starts the node maintenance process on the data node. These processes can include a node reboot, an
        Opensearch or Elasticsearch process restart, or a Dashboard or Kibana restart.

        Args:
            domain_name: The name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/domainMaintenance"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainDomainMaintenance202111Request
                    | OpensearchDomainDomainMaintenance202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartDomainMaintenanceResponse],
            error_mapper=start_domain_maintenance_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates tags with an OpenSearch Serverless resource. For more information, see Tagging Amazon OpenSearch
        Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource_amazon_open_search_service_operations_api(
        self,
        arn: str,
        *,
        body: OsisTagResource202211Request | OsisTagResource202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAmazonOpenSearchServiceOperationsApiErrorBody]:
        """Tags an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon OpenSearch Ingestion
        pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/tagResource"),
            query_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisTagResource202211Request | OsisTagResource202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_amazon_open_search_service_operations_api_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes a tag or set of tags from an OpenSearch Serverless resource. For more information, see Tagging Amazon
        OpenSearch Serverless collections.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource_amazon_open_search_service_operations_api(
        self,
        arn: str,
        *,
        body: OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResourceAmazonOpenSearchServiceOperationsApiErrorBody]:
        """Removes one or more tags from an OpenSearch Ingestion pipeline. For more information, see Tagging Amazon
        OpenSearch Ingestion pipelines.

        Args:
            arn: The Amazon Resource Name (ARN) of the pipeline to remove tags from.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/2022-01-01/osis/untagResource"),
            query_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OsisUntagResource202211Request | OsisUntagResource202211RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_amazon_open_search_service_operations_api_error_mapper,
            request_options=request_options,
        )

    async def update_account_settings(
        self,
        x_amz_target: XAmzTargetUpdateAccountSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAccountSettingsErrorBody]:
        """Update the OpenSearch Serverless settings for the current Amazon Web Services account. For more information,
        see Managing capacity limits for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateAccountSettings"),
            headers=[
                param[XAmzTargetUpdateAccountSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_account_settings_error_mapper,
            request_options=request_options,
        )

    async def update_clone(
        self,
        domain_name: str,
        *,
        body: OpensearchDomainClone202111Request | OpensearchDomainClone202111RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCloneResponse, UpdateCloneErrorBody]:
        """Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search
        traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change
        the retention period. Specify exactly one of TrafficSplitOptions, CutoverOptions, or RetentionOptions in each
        request.

        Args:
            domain_name: The name of the domain that has a cloned blue/green upgrade in progress.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/clone"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpensearchDomainClone202111Request | OpensearchDomainClone202111RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCloneResponse],
            error_mapper=update_clone_error_mapper,
            request_options=request_options,
        )

    async def update_clone1(
        self,
        domain_name: str,
        *,
        body: EsDomainClone201511Request | EsDomainClone201511RequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCloneResponse, UpdateClone1ErrorBody]:
        """Manages a cloned blue/green upgrade that is in progress on a domain. Use it to shift a percentage of search
        traffic to the cloned cluster, to cut over to the cloned cluster or back to the primary cluster, or to change
        the retention period. Specify exactly one of TrafficSplitOptions, CutoverOptions, or RetentionOptions in each
        request.

        Args:
            domain_name: The name of the domain that has a cloned blue/green upgrade in progress.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2015-01-01/es/domain/{DomainName}/clone"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EsDomainClone201511Request | EsDomainClone201511RequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCloneResponse],
            error_mapper=update_clone1_error_mapper,
            request_options=request_options,
        )

    async def update_scheduled_action(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainScheduledActionUpdate202111Request
            | OpensearchDomainScheduledActionUpdate202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateScheduledActionResponse, UpdateScheduledActionErrorBody]:
        """Reschedules a planned domain configuration change for a later time. This change can be a scheduled service
        software update or a blue/green Auto-Tune enhancement.

        Args:
            domain_name: The name of the domain to reschedule an action for.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/scheduledAction/update"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainScheduledActionUpdate202111Request
                    | OpensearchDomainScheduledActionUpdate202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateScheduledActionResponse],
            error_mapper=update_scheduled_action_error_mapper,
            request_options=request_options,
        )
