from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_snapshot_pause_options import AutomatedSnapshotPauseOptions, AutomatedSnapshotPauseOptionsDict
from .deployment_strategy_options import DeploymentStrategyOptions, DeploymentStrategyOptionsDict
from .elasticsearch_cluster_config import ElasticsearchClusterConfig, ElasticsearchClusterConfigDict
from .enums.domain_processing_status import DomainProcessingStatusOrStr
from .enums.engine_mode_amazon_open_search_service_es_api import EngineModeAmazonOpenSearchServiceEsApiOrStr
from .enums.use_case_amazon_open_search_service_es_api import UseCaseAmazonOpenSearchServiceEsApiOrStr
from .es_advanced_security_options import EsAdvancedSecurityOptions, EsAdvancedSecurityOptionsDict
from .es_auto_tune_options_output import EsAutoTuneOptionsOutput, EsAutoTuneOptionsOutputDict
from .es_change_progress_details import EsChangeProgressDetails, EsChangeProgressDetailsDict
from .es_cognito_options import EsCognitoOptions, EsCognitoOptionsDict
from .es_domain_endpoint_options import EsDomainEndpointOptions, EsDomainEndpointOptionsDict
from .es_ebs_options import EsEbsOptions, EsEbsOptionsDict
from .es_encryption_at_rest_options import EsEncryptionAtRestOptions, EsEncryptionAtRestOptionsDict
from .es_log_publishing_option import EsLogPublishingOption, EsLogPublishingOptionDict
from .es_node_to_node_encryption_options import EsNodeToNodeEncryptionOptions, EsNodeToNodeEncryptionOptionsDict
from .es_service_software_options import EsServiceSoftwareOptions, EsServiceSoftwareOptionsDict
from .es_snapshot_options import EsSnapshotOptions, EsSnapshotOptionsDict
from .es_vpc_derived_info import EsVpcDerivedInfo, EsVpcDerivedInfoDict
from .modifying_properties import ModifyingProperties, ModifyingPropertiesDict


class ElasticsearchDomainStatus(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The unique identifier for the specified Elasticsearch domain."""

    domain_name: str = Field(alias="DomainName")
    """The name of an Elasticsearch domain. Domain names are unique across the domains owned by an account within an AWS
    region. Domain names start with a letter or number and can contain the following characters: a-z (lowercase), 0-9,
    and - (hyphen)."""

    arn: str = Field(alias="ARN")
    """The Amazon resource name (ARN) of an Elasticsearch domain. See Identifiers for IAM Entities in Using AWS Identity
    and Access Management for more information."""

    created: Optional[bool] = Field(default=UNSET, alias="Created")
    """The domain creation status. True if the creation of an Elasticsearch domain is complete. False if domain creation
    is still in progress."""

    deleted: Optional[bool] = Field(default=UNSET, alias="Deleted")
    """The domain deletion status. True if a delete request has been received for the domain but resource cleanup is
    still in progress. False if the domain has not been deleted. Once domain deletion is complete, the status of the
    domain is no longer returned."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """The Elasticsearch domain endpoint that you use to submit index and search requests."""

    endpoints: Optional[dict[str, str]] = Field(default=UNSET, alias="Endpoints")
    """Map containing the Elasticsearch domain endpoints used to submit index and search requests. Example key, value:
    'vpc','vpc-endpoint-h2dsd34efgyghrtguk5gt6j2foh4.us-east-1.es.amazonaws.com'."""

    processing: Optional[bool] = Field(default=UNSET, alias="Processing")
    """The status of the Elasticsearch domain configuration. True if Amazon Elasticsearch Service is processing
    configuration changes. False if the configuration is active."""

    upgrade_processing: Optional[bool] = Field(default=UNSET, alias="UpgradeProcessing")
    """The status of an Elasticsearch domain version upgrade. True if Amazon Elasticsearch Service is undergoing a
    version upgrade. False if the configuration is active."""

    elasticsearch_version: Optional[str] = Field(default=UNSET, alias="ElasticsearchVersion")
    elasticsearch_cluster_config: ElasticsearchClusterConfig = Field(alias="ElasticsearchClusterConfig")
    ebs_options: Optional[EsEbsOptions] = Field(default=UNSET, alias="EBSOptions")
    access_policies: Optional[str] = Field(default=UNSET, alias="AccessPolicies")
    """IAM access policy as a JSON-formatted string."""

    snapshot_options: Optional[EsSnapshotOptions] = Field(default=UNSET, alias="SnapshotOptions")
    vpc_options: Optional[EsVpcDerivedInfo] = Field(default=UNSET, alias="VPCOptions")
    cognito_options: Optional[EsCognitoOptions] = Field(default=UNSET, alias="CognitoOptions")
    encryption_at_rest_options: Optional[EsEncryptionAtRestOptions] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    node_to_node_encryption_options: Optional[EsNodeToNodeEncryptionOptions] = Field(
        default=UNSET, alias="NodeToNodeEncryptionOptions"
    )
    advanced_options: Optional[dict[str, str]] = Field(default=UNSET, alias="AdvancedOptions")
    """Specifies the status of the AdvancedOptions"""

    log_publishing_options: Optional[dict[str, EsLogPublishingOption]] = Field(
        default=UNSET, alias="LogPublishingOptions"
    )
    """Log publishing options for the given domain."""

    service_software_options: Optional[EsServiceSoftwareOptions] = Field(default=UNSET, alias="ServiceSoftwareOptions")
    domain_endpoint_options: Optional[EsDomainEndpointOptions] = Field(default=UNSET, alias="DomainEndpointOptions")
    advanced_security_options: Optional[EsAdvancedSecurityOptions] = Field(
        default=UNSET, alias="AdvancedSecurityOptions"
    )
    auto_tune_options: Optional[EsAutoTuneOptionsOutput] = Field(default=UNSET, alias="AutoTuneOptions")
    change_progress_details: Optional[EsChangeProgressDetails] = Field(default=UNSET, alias="ChangeProgressDetails")
    domain_processing_status: Optional[DomainProcessingStatusOrStr] = Field(
        default=UNSET, alias="DomainProcessingStatus"
    )
    """The status of any changes that are currently in progress for the domain."""

    modifying_properties: Optional[list[ModifyingProperties]] = Field(default=UNSET, alias="ModifyingProperties")
    """Information about the domain properties that are currently being modified."""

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


class ElasticsearchDomainStatusDict(TypedDict):
    domain_id: str
    domain_name: str
    arn: str
    created: NotRequired[bool]
    deleted: NotRequired[bool]
    endpoint: NotRequired[str]
    endpoints: NotRequired[dict[str, str]]
    processing: NotRequired[bool]
    upgrade_processing: NotRequired[bool]
    elasticsearch_version: NotRequired[str]
    elasticsearch_cluster_config: ElasticsearchClusterConfigDict
    ebs_options: NotRequired[EsEbsOptionsDict]
    access_policies: NotRequired[str]
    snapshot_options: NotRequired[EsSnapshotOptionsDict]
    vpc_options: NotRequired[EsVpcDerivedInfoDict]
    cognito_options: NotRequired[EsCognitoOptionsDict]
    encryption_at_rest_options: NotRequired[EsEncryptionAtRestOptionsDict]
    node_to_node_encryption_options: NotRequired[EsNodeToNodeEncryptionOptionsDict]
    advanced_options: NotRequired[dict[str, str]]
    log_publishing_options: NotRequired[dict[str, EsLogPublishingOptionDict]]
    service_software_options: NotRequired[EsServiceSoftwareOptionsDict]
    domain_endpoint_options: NotRequired[EsDomainEndpointOptionsDict]
    advanced_security_options: NotRequired[EsAdvancedSecurityOptionsDict]
    auto_tune_options: NotRequired[EsAutoTuneOptionsOutputDict]
    change_progress_details: NotRequired[EsChangeProgressDetailsDict]
    domain_processing_status: NotRequired[DomainProcessingStatusOrStr]
    modifying_properties: NotRequired[list[ModifyingPropertiesDict]]
    deployment_strategy_options: NotRequired[DeploymentStrategyOptionsDict]
    automated_snapshot_pause_options: NotRequired[AutomatedSnapshotPauseOptionsDict]
    use_case: NotRequired[UseCaseAmazonOpenSearchServiceEsApiOrStr]
    engine_mode: NotRequired[EngineModeAmazonOpenSearchServiceEsApiOrStr]
