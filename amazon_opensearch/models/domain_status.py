from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_security_options import AdvancedSecurityOptions, AdvancedSecurityOptionsDict
from .aiml_options_output import AimlOptionsOutput, AimlOptionsOutputDict
from .auto_tune_options_output import AutoTuneOptionsOutput, AutoTuneOptionsOutputDict
from .automated_snapshot_pause_options import AutomatedSnapshotPauseOptions, AutomatedSnapshotPauseOptionsDict
from .change_progress_details import ChangeProgressDetails, ChangeProgressDetailsDict
from .cluster_config import ClusterConfig, ClusterConfigDict
from .cognito_options import CognitoOptions, CognitoOptionsDict
from .deployment_strategy_options import DeploymentStrategyOptions, DeploymentStrategyOptionsDict
from .domain_endpoint_options import DomainEndpointOptions, DomainEndpointOptionsDict
from .ebs_options import EbsOptions, EbsOptionsDict
from .encryption_at_rest_options import EncryptionAtRestOptions, EncryptionAtRestOptionsDict
from .enums.domain_processing_status import DomainProcessingStatusOrStr
from .enums.engine_mode_amazon_open_search_service_es_api import EngineModeAmazonOpenSearchServiceEsApiOrStr
from .enums.ip_address_type_amazon_open_search_service_open_search_api import (
    IpAddressTypeAmazonOpenSearchServiceOpenSearchApiOrStr,
)
from .enums.use_case_amazon_open_search_service_es_api import UseCaseAmazonOpenSearchServiceEsApiOrStr
from .identity_center_options import IdentityCenterOptions, IdentityCenterOptionsDict
from .log_publishing_option import LogPublishingOption, LogPublishingOptionDict
from .modifying_properties import ModifyingProperties, ModifyingPropertiesDict
from .node_to_node_encryption_options import NodeToNodeEncryptionOptions, NodeToNodeEncryptionOptionsDict
from .off_peak_window_options import OffPeakWindowOptions, OffPeakWindowOptionsDict
from .service_software_options import ServiceSoftwareOptions, ServiceSoftwareOptionsDict
from .snapshot_options import SnapshotOptions, SnapshotOptionsDict
from .software_update_options import SoftwareUpdateOptions, SoftwareUpdateOptionsDict
from .vpc_derived_info import VpcDerivedInfo, VpcDerivedInfoDict


class DomainStatus(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """Unique identifier for the domain."""

    domain_name: str = Field(alias="DomainName")
    """Name of the domain. Domain names are unique across all domains owned by the same account within an Amazon Web
    Services Region."""

    arn: str = Field(alias="ARN")
    """The Amazon Resource Name (ARN) of the domain. For more information, see IAM identifiers in the Amazon Web
    Services Identity and Access Management User Guide."""

    created: Optional[bool] = Field(default=UNSET, alias="Created")
    """Creation status of an OpenSearch Service domain. True if domain creation is complete. False if domain creation is
    still in progress."""

    deleted: Optional[bool] = Field(default=UNSET, alias="Deleted")
    """Deletion status of an OpenSearch Service domain. True if domain deletion is complete. False if domain deletion is
    still in progress. Once deletion is complete, the status of the domain is no longer returned."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """Domain-specific endpoint used to submit index, search, and data upload requests to the domain."""

    endpoint_v2: Optional[str] = Field(default=UNSET, alias="EndpointV2")
    """If IPAddressType to set to dualstack, a version 2 domain endpoint is provisioned. This endpoint functions like a
    normal endpoint, except that it works with both IPv4 and IPv6 IP addresses. Normal endpoints work only with IPv4 IP
    addresses."""

    endpoints: Optional[dict[str, str]] = Field(default=UNSET, alias="Endpoints")
    """The key-value pair that exists if the OpenSearch Service domain uses VPC endpoints. For example: IPv4 IP
    addresses - 'vpc','vpc-endpoint-h2dsd34efgyghrtguk5gt6j2foh4.us-east-1.es.amazonaws.com' Dual stack IP addresses -
    'vpcv2':'vpc-endpoint-h2dsd34efgyghrtguk5gt6j2foh4.aos.us-east-1.on.aws'"""

    domain_endpoint_v2_hosted_zone_id: Optional[str] = Field(default=UNSET, alias="DomainEndpointV2HostedZoneId")
    """The dual stack hosted zone ID for the domain."""

    processing: Optional[bool] = Field(default=UNSET, alias="Processing")
    """The status of the domain configuration. True if OpenSearch Service is processing configuration changes. False if
    the configuration is active."""

    upgrade_processing: Optional[bool] = Field(default=UNSET, alias="UpgradeProcessing")
    """The status of a domain version upgrade to a new version of OpenSearch or Elasticsearch. True if OpenSearch
    Service is in the process of a version upgrade. False if the configuration is active."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Version of OpenSearch or Elasticsearch that the domain is running, in the format Elasticsearch_X.Y or
    OpenSearch_X.Y."""

    cluster_config: ClusterConfig = Field(alias="ClusterConfig")
    ebs_options: Optional[EbsOptions] = Field(default=UNSET, alias="EBSOptions")
    access_policies: Optional[str] = Field(default=UNSET, alias="AccessPolicies")
    """Identity and Access Management (IAM) policy document specifying the access policies for the domain."""

    ip_address_type: Optional[IpAddressTypeAmazonOpenSearchServiceOpenSearchApiOrStr] = Field(
        default=UNSET, alias="IPAddressType"
    )
    """The type of IP addresses supported by the endpoint for the domain."""

    snapshot_options: Optional[SnapshotOptions] = Field(default=UNSET, alias="SnapshotOptions")
    vpc_options: Optional[VpcDerivedInfo] = Field(default=UNSET, alias="VPCOptions")
    cognito_options: Optional[CognitoOptions] = Field(default=UNSET, alias="CognitoOptions")
    encryption_at_rest_options: Optional[EncryptionAtRestOptions] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    node_to_node_encryption_options: Optional[NodeToNodeEncryptionOptions] = Field(
        default=UNSET, alias="NodeToNodeEncryptionOptions"
    )
    advanced_options: Optional[dict[str, str]] = Field(default=UNSET, alias="AdvancedOptions")
    """Key-value pairs that specify advanced configuration options."""

    log_publishing_options: Optional[dict[str, LogPublishingOption]] = Field(
        default=UNSET, alias="LogPublishingOptions"
    )
    """Log publishing options for the domain."""

    service_software_options: Optional[ServiceSoftwareOptions] = Field(default=UNSET, alias="ServiceSoftwareOptions")
    domain_endpoint_options: Optional[DomainEndpointOptions] = Field(default=UNSET, alias="DomainEndpointOptions")
    advanced_security_options: Optional[AdvancedSecurityOptions] = Field(default=UNSET, alias="AdvancedSecurityOptions")
    identity_center_options: Optional[IdentityCenterOptions] = Field(default=UNSET, alias="IdentityCenterOptions")
    auto_tune_options: Optional[AutoTuneOptionsOutput] = Field(default=UNSET, alias="AutoTuneOptions")
    change_progress_details: Optional[ChangeProgressDetails] = Field(default=UNSET, alias="ChangeProgressDetails")
    off_peak_window_options: Optional[OffPeakWindowOptions] = Field(default=UNSET, alias="OffPeakWindowOptions")
    software_update_options: Optional[SoftwareUpdateOptions] = Field(default=UNSET, alias="SoftwareUpdateOptions")
    domain_processing_status: Optional[DomainProcessingStatusOrStr] = Field(
        default=UNSET, alias="DomainProcessingStatus"
    )
    """The status of any changes that are currently in progress for the domain."""

    modifying_properties: Optional[list[ModifyingProperties]] = Field(default=UNSET, alias="ModifyingProperties")
    """Information about the domain properties that are currently being modified."""

    aiml_options: Optional[AimlOptionsOutput] = Field(default=UNSET, alias="AIMLOptions")
    deployment_strategy_options: Optional[DeploymentStrategyOptions] = Field(
        default=UNSET, alias="DeploymentStrategyOptions"
    )
    automated_snapshot_pause_options: Optional[AutomatedSnapshotPauseOptions] = Field(
        default=UNSET, alias="AutomatedSnapshotPauseOptions"
    )
    use_case: Optional[UseCaseAmazonOpenSearchServiceEsApiOrStr] = Field(default=UNSET, alias="UseCase")
    """The primary use case for the domain."""

    engine_mode: Optional[EngineModeAmazonOpenSearchServiceEsApiOrStr] = Field(default=UNSET, alias="EngineMode")
    """The engine mode for the domain."""


class DomainStatusDict(TypedDict):
    domain_id: str
    domain_name: str
    arn: str
    created: NotRequired[bool]
    deleted: NotRequired[bool]
    endpoint: NotRequired[str]
    endpoint_v2: NotRequired[str]
    endpoints: NotRequired[dict[str, str]]
    domain_endpoint_v2_hosted_zone_id: NotRequired[str]
    processing: NotRequired[bool]
    upgrade_processing: NotRequired[bool]
    engine_version: NotRequired[str]
    cluster_config: ClusterConfigDict
    ebs_options: NotRequired[EbsOptionsDict]
    access_policies: NotRequired[str]
    ip_address_type: NotRequired[IpAddressTypeAmazonOpenSearchServiceOpenSearchApiOrStr]
    snapshot_options: NotRequired[SnapshotOptionsDict]
    vpc_options: NotRequired[VpcDerivedInfoDict]
    cognito_options: NotRequired[CognitoOptionsDict]
    encryption_at_rest_options: NotRequired[EncryptionAtRestOptionsDict]
    node_to_node_encryption_options: NotRequired[NodeToNodeEncryptionOptionsDict]
    advanced_options: NotRequired[dict[str, str]]
    log_publishing_options: NotRequired[dict[str, LogPublishingOptionDict]]
    service_software_options: NotRequired[ServiceSoftwareOptionsDict]
    domain_endpoint_options: NotRequired[DomainEndpointOptionsDict]
    advanced_security_options: NotRequired[AdvancedSecurityOptionsDict]
    identity_center_options: NotRequired[IdentityCenterOptionsDict]
    auto_tune_options: NotRequired[AutoTuneOptionsOutputDict]
    change_progress_details: NotRequired[ChangeProgressDetailsDict]
    off_peak_window_options: NotRequired[OffPeakWindowOptionsDict]
    software_update_options: NotRequired[SoftwareUpdateOptionsDict]
    domain_processing_status: NotRequired[DomainProcessingStatusOrStr]
    modifying_properties: NotRequired[list[ModifyingPropertiesDict]]
    aiml_options: NotRequired[AimlOptionsOutputDict]
    deployment_strategy_options: NotRequired[DeploymentStrategyOptionsDict]
    automated_snapshot_pause_options: NotRequired[AutomatedSnapshotPauseOptionsDict]
    use_case: NotRequired[UseCaseAmazonOpenSearchServiceEsApiOrStr]
    engine_mode: NotRequired[EngineModeAmazonOpenSearchServiceEsApiOrStr]
