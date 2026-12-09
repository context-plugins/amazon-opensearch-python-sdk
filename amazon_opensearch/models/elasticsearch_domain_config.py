from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_security_options_status import AdvancedSecurityOptionsStatus, AdvancedSecurityOptionsStatusDict
from .auto_tune_options_status import AutoTuneOptionsStatus, AutoTuneOptionsStatusDict
from .automated_snapshot_pause_options_status import (
    AutomatedSnapshotPauseOptionsStatus,
    AutomatedSnapshotPauseOptionsStatusDict,
)
from .cognito_options_status import CognitoOptionsStatus, CognitoOptionsStatusDict
from .deployment_strategy_options_status import DeploymentStrategyOptionsStatus, DeploymentStrategyOptionsStatusDict
from .domain_endpoint_options_status import DomainEndpointOptionsStatus, DomainEndpointOptionsStatusDict
from .ebs_options_status import EbsOptionsStatus, EbsOptionsStatusDict
from .elasticsearch_cluster_config_status import ElasticsearchClusterConfigStatus, ElasticsearchClusterConfigStatusDict
from .elasticsearch_version_status import ElasticsearchVersionStatus, ElasticsearchVersionStatusDict
from .encryption_at_rest_options_status import EncryptionAtRestOptionsStatus, EncryptionAtRestOptionsStatusDict
from .engine_mode_status import EngineModeStatus, EngineModeStatusDict
from .es_access_policies_status import EsAccessPoliciesStatus, EsAccessPoliciesStatusDict
from .es_advanced_options_status import EsAdvancedOptionsStatus, EsAdvancedOptionsStatusDict
from .es_change_progress_details import EsChangeProgressDetails, EsChangeProgressDetailsDict
from .es_log_publishing_options_status import EsLogPublishingOptionsStatus, EsLogPublishingOptionsStatusDict
from .modifying_properties import ModifyingProperties, ModifyingPropertiesDict
from .node_to_node_encryption_options_status import (
    NodeToNodeEncryptionOptionsStatus,
    NodeToNodeEncryptionOptionsStatusDict,
)
from .snapshot_options_status import SnapshotOptionsStatus, SnapshotOptionsStatusDict
from .use_case_status import UseCaseStatus, UseCaseStatusDict
from .vpc_derived_info_status import VpcDerivedInfoStatus, VpcDerivedInfoStatusDict


class ElasticsearchDomainConfig(SdkBaseModel):
    elasticsearch_version: Optional[ElasticsearchVersionStatus] = Field(default=UNSET, alias="ElasticsearchVersion")
    elasticsearch_cluster_config: Optional[ElasticsearchClusterConfigStatus] = Field(
        default=UNSET, alias="ElasticsearchClusterConfig"
    )
    ebs_options: Optional[EbsOptionsStatus] = Field(default=UNSET, alias="EBSOptions")
    access_policies: Optional[EsAccessPoliciesStatus] = Field(default=UNSET, alias="AccessPolicies")
    snapshot_options: Optional[SnapshotOptionsStatus] = Field(default=UNSET, alias="SnapshotOptions")
    vpc_options: Optional[VpcDerivedInfoStatus] = Field(default=UNSET, alias="VPCOptions")
    cognito_options: Optional[CognitoOptionsStatus] = Field(default=UNSET, alias="CognitoOptions")
    encryption_at_rest_options: Optional[EncryptionAtRestOptionsStatus] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    node_to_node_encryption_options: Optional[NodeToNodeEncryptionOptionsStatus] = Field(
        default=UNSET, alias="NodeToNodeEncryptionOptions"
    )
    advanced_options: Optional[EsAdvancedOptionsStatus] = Field(default=UNSET, alias="AdvancedOptions")
    log_publishing_options: Optional[EsLogPublishingOptionsStatus] = Field(default=UNSET, alias="LogPublishingOptions")
    domain_endpoint_options: Optional[DomainEndpointOptionsStatus] = Field(default=UNSET, alias="DomainEndpointOptions")
    advanced_security_options: Optional[AdvancedSecurityOptionsStatus] = Field(
        default=UNSET, alias="AdvancedSecurityOptions"
    )
    auto_tune_options: Optional[AutoTuneOptionsStatus] = Field(default=UNSET, alias="AutoTuneOptions")
    change_progress_details: Optional[EsChangeProgressDetails] = Field(default=UNSET, alias="ChangeProgressDetails")
    modifying_properties: Optional[list[ModifyingProperties]] = Field(default=UNSET, alias="ModifyingProperties")
    """Information about the domain properties that are currently being modified."""

    deployment_strategy_options: Optional[DeploymentStrategyOptionsStatus] = Field(
        default=UNSET, alias="DeploymentStrategyOptions"
    )
    automated_snapshot_pause_options: Optional[AutomatedSnapshotPauseOptionsStatus] = Field(
        default=UNSET, alias="AutomatedSnapshotPauseOptions"
    )
    use_case: Optional[UseCaseStatus] = Field(default=UNSET, alias="UseCase")
    engine_mode: Optional[EngineModeStatus] = Field(default=UNSET, alias="EngineMode")


class ElasticsearchDomainConfigDict(TypedDict):
    elasticsearch_version: NotRequired[ElasticsearchVersionStatusDict]
    elasticsearch_cluster_config: NotRequired[ElasticsearchClusterConfigStatusDict]
    ebs_options: NotRequired[EbsOptionsStatusDict]
    access_policies: NotRequired[EsAccessPoliciesStatusDict]
    snapshot_options: NotRequired[SnapshotOptionsStatusDict]
    vpc_options: NotRequired[VpcDerivedInfoStatusDict]
    cognito_options: NotRequired[CognitoOptionsStatusDict]
    encryption_at_rest_options: NotRequired[EncryptionAtRestOptionsStatusDict]
    node_to_node_encryption_options: NotRequired[NodeToNodeEncryptionOptionsStatusDict]
    advanced_options: NotRequired[EsAdvancedOptionsStatusDict]
    log_publishing_options: NotRequired[EsLogPublishingOptionsStatusDict]
    domain_endpoint_options: NotRequired[DomainEndpointOptionsStatusDict]
    advanced_security_options: NotRequired[AdvancedSecurityOptionsStatusDict]
    auto_tune_options: NotRequired[AutoTuneOptionsStatusDict]
    change_progress_details: NotRequired[EsChangeProgressDetailsDict]
    modifying_properties: NotRequired[list[ModifyingPropertiesDict]]
    deployment_strategy_options: NotRequired[DeploymentStrategyOptionsStatusDict]
    automated_snapshot_pause_options: NotRequired[AutomatedSnapshotPauseOptionsStatusDict]
    use_case: NotRequired[UseCaseStatusDict]
    engine_mode: NotRequired[EngineModeStatusDict]
