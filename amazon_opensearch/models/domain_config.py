from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_policies_status import AccessPoliciesStatus, AccessPoliciesStatusDict
from .advanced_options_status import AdvancedOptionsStatus, AdvancedOptionsStatusDict
from .advanced_security_options_status import AdvancedSecurityOptionsStatus, AdvancedSecurityOptionsStatusDict
from .aiml_options_status import AimlOptionsStatus, AimlOptionsStatusDict
from .auto_tune_options_status import AutoTuneOptionsStatus, AutoTuneOptionsStatusDict
from .automated_snapshot_pause_options_status import (
    AutomatedSnapshotPauseOptionsStatus,
    AutomatedSnapshotPauseOptionsStatusDict,
)
from .change_progress_details import ChangeProgressDetails, ChangeProgressDetailsDict
from .cluster_config_status import ClusterConfigStatus, ClusterConfigStatusDict
from .cognito_options_status import CognitoOptionsStatus, CognitoOptionsStatusDict
from .deployment_strategy_options_status import DeploymentStrategyOptionsStatus, DeploymentStrategyOptionsStatusDict
from .domain_endpoint_options_status import DomainEndpointOptionsStatus, DomainEndpointOptionsStatusDict
from .ebs_options_status import EbsOptionsStatus, EbsOptionsStatusDict
from .encryption_at_rest_options_status import EncryptionAtRestOptionsStatus, EncryptionAtRestOptionsStatusDict
from .engine_mode_status import EngineModeStatus, EngineModeStatusDict
from .identity_center_options_status import IdentityCenterOptionsStatus, IdentityCenterOptionsStatusDict
from .ip_address_type_status import IpAddressTypeStatus, IpAddressTypeStatusDict
from .log_publishing_options_status import LogPublishingOptionsStatus, LogPublishingOptionsStatusDict
from .modifying_properties import ModifyingProperties, ModifyingPropertiesDict
from .node_to_node_encryption_options_status import (
    NodeToNodeEncryptionOptionsStatus,
    NodeToNodeEncryptionOptionsStatusDict,
)
from .off_peak_window_options_status import OffPeakWindowOptionsStatus, OffPeakWindowOptionsStatusDict
from .snapshot_options_status import SnapshotOptionsStatus, SnapshotOptionsStatusDict
from .software_update_options_status import SoftwareUpdateOptionsStatus, SoftwareUpdateOptionsStatusDict
from .use_case_status import UseCaseStatus, UseCaseStatusDict
from .version_status import VersionStatus, VersionStatusDict
from .vpc_derived_info_status import VpcDerivedInfoStatus, VpcDerivedInfoStatusDict


class DomainConfig(SdkBaseModel):
    engine_version: Optional[VersionStatus] = Field(default=UNSET, alias="EngineVersion")
    cluster_config: Optional[ClusterConfigStatus] = Field(default=UNSET, alias="ClusterConfig")
    ebs_options: Optional[EbsOptionsStatus] = Field(default=UNSET, alias="EBSOptions")
    access_policies: Optional[AccessPoliciesStatus] = Field(default=UNSET, alias="AccessPolicies")
    ip_address_type: Optional[IpAddressTypeStatus] = Field(default=UNSET, alias="IPAddressType")
    snapshot_options: Optional[SnapshotOptionsStatus] = Field(default=UNSET, alias="SnapshotOptions")
    vpc_options: Optional[VpcDerivedInfoStatus] = Field(default=UNSET, alias="VPCOptions")
    cognito_options: Optional[CognitoOptionsStatus] = Field(default=UNSET, alias="CognitoOptions")
    encryption_at_rest_options: Optional[EncryptionAtRestOptionsStatus] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    node_to_node_encryption_options: Optional[NodeToNodeEncryptionOptionsStatus] = Field(
        default=UNSET, alias="NodeToNodeEncryptionOptions"
    )
    advanced_options: Optional[AdvancedOptionsStatus] = Field(default=UNSET, alias="AdvancedOptions")
    log_publishing_options: Optional[LogPublishingOptionsStatus] = Field(default=UNSET, alias="LogPublishingOptions")
    domain_endpoint_options: Optional[DomainEndpointOptionsStatus] = Field(default=UNSET, alias="DomainEndpointOptions")
    advanced_security_options: Optional[AdvancedSecurityOptionsStatus] = Field(
        default=UNSET, alias="AdvancedSecurityOptions"
    )
    identity_center_options: Optional[IdentityCenterOptionsStatus] = Field(default=UNSET, alias="IdentityCenterOptions")
    auto_tune_options: Optional[AutoTuneOptionsStatus] = Field(default=UNSET, alias="AutoTuneOptions")
    change_progress_details: Optional[ChangeProgressDetails] = Field(default=UNSET, alias="ChangeProgressDetails")
    off_peak_window_options: Optional[OffPeakWindowOptionsStatus] = Field(default=UNSET, alias="OffPeakWindowOptions")
    software_update_options: Optional[SoftwareUpdateOptionsStatus] = Field(default=UNSET, alias="SoftwareUpdateOptions")
    modifying_properties: Optional[list[ModifyingProperties]] = Field(default=UNSET, alias="ModifyingProperties")
    """Information about the domain properties that are currently being modified."""

    aiml_options: Optional[AimlOptionsStatus] = Field(default=UNSET, alias="AIMLOptions")
    deployment_strategy_options: Optional[DeploymentStrategyOptionsStatus] = Field(
        default=UNSET, alias="DeploymentStrategyOptions"
    )
    automated_snapshot_pause_options: Optional[AutomatedSnapshotPauseOptionsStatus] = Field(
        default=UNSET, alias="AutomatedSnapshotPauseOptions"
    )
    use_case: Optional[UseCaseStatus] = Field(default=UNSET, alias="UseCase")
    engine_mode: Optional[EngineModeStatus] = Field(default=UNSET, alias="EngineMode")


class DomainConfigDict(TypedDict):
    engine_version: NotRequired[VersionStatusDict]
    cluster_config: NotRequired[ClusterConfigStatusDict]
    ebs_options: NotRequired[EbsOptionsStatusDict]
    access_policies: NotRequired[AccessPoliciesStatusDict]
    ip_address_type: NotRequired[IpAddressTypeStatusDict]
    snapshot_options: NotRequired[SnapshotOptionsStatusDict]
    vpc_options: NotRequired[VpcDerivedInfoStatusDict]
    cognito_options: NotRequired[CognitoOptionsStatusDict]
    encryption_at_rest_options: NotRequired[EncryptionAtRestOptionsStatusDict]
    node_to_node_encryption_options: NotRequired[NodeToNodeEncryptionOptionsStatusDict]
    advanced_options: NotRequired[AdvancedOptionsStatusDict]
    log_publishing_options: NotRequired[LogPublishingOptionsStatusDict]
    domain_endpoint_options: NotRequired[DomainEndpointOptionsStatusDict]
    advanced_security_options: NotRequired[AdvancedSecurityOptionsStatusDict]
    identity_center_options: NotRequired[IdentityCenterOptionsStatusDict]
    auto_tune_options: NotRequired[AutoTuneOptionsStatusDict]
    change_progress_details: NotRequired[ChangeProgressDetailsDict]
    off_peak_window_options: NotRequired[OffPeakWindowOptionsStatusDict]
    software_update_options: NotRequired[SoftwareUpdateOptionsStatusDict]
    modifying_properties: NotRequired[list[ModifyingPropertiesDict]]
    aiml_options: NotRequired[AimlOptionsStatusDict]
    deployment_strategy_options: NotRequired[DeploymentStrategyOptionsStatusDict]
    automated_snapshot_pause_options: NotRequired[AutomatedSnapshotPauseOptionsStatusDict]
    use_case: NotRequired[UseCaseStatusDict]
    engine_mode: NotRequired[EngineModeStatusDict]
