from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_security_options_input import AdvancedSecurityOptionsInput, AdvancedSecurityOptionsInputDict
from .aiml_options_input import AimlOptionsInput, AimlOptionsInputDict
from .auto_tune_options import AutoTuneOptions, AutoTuneOptionsDict
from .automated_snapshot_pause_request_options import (
    AutomatedSnapshotPauseRequestOptions,
    AutomatedSnapshotPauseRequestOptionsDict,
)
from .cluster_config import ClusterConfig, ClusterConfigDict
from .cognito_options import CognitoOptions, CognitoOptionsDict
from .deployment_strategy_options import DeploymentStrategyOptions, DeploymentStrategyOptionsDict
from .domain_endpoint_options import DomainEndpointOptions, DomainEndpointOptionsDict
from .ebs_options import EbsOptions, EbsOptionsDict
from .encryption_at_rest_options import EncryptionAtRestOptions, EncryptionAtRestOptionsDict
from .enums.dry_run_mode import DryRunModeOrStr
from .enums.engine_mode import EngineModeOrStr
from .enums.ip_address_type import IpAddressTypeOrStr
from .enums.use_case import UseCaseOrStr
from .identity_center_options_input import IdentityCenterOptionsInput, IdentityCenterOptionsInputDict
from .log_publishing_option import LogPublishingOption, LogPublishingOptionDict
from .node_to_node_encryption_options import NodeToNodeEncryptionOptions, NodeToNodeEncryptionOptionsDict
from .off_peak_window_options import OffPeakWindowOptions, OffPeakWindowOptionsDict
from .snapshot_options import SnapshotOptions, SnapshotOptionsDict
from .software_update_options import SoftwareUpdateOptions, SoftwareUpdateOptionsDict
from .vpc_options import VpcOptions, VpcOptionsDict


class OpensearchDomainConfig202111Request(SdkBaseModel):
    cluster_config: Optional[ClusterConfig] = Field(default=UNSET, alias="ClusterConfig")
    ebs_options: Optional[EbsOptions] = Field(default=UNSET, alias="EBSOptions")
    snapshot_options: Optional[SnapshotOptions] = Field(default=UNSET, alias="SnapshotOptions")
    vpc_options: Optional[VpcOptions] = Field(default=UNSET, alias="VPCOptions")
    cognito_options: Optional[CognitoOptions] = Field(default=UNSET, alias="CognitoOptions")
    advanced_options: Optional[dict[str, str]] = Field(default=UNSET, alias="AdvancedOptions")
    """Key-value pairs to specify advanced configuration options. The following key-value pairs are supported:
    "rest.action.multi.allow_explicit_index": "true" | "false" - Note the use of a string rather than a boolean.
    Specifies whether explicit references to indexes are allowed inside the body of HTTP requests. If you want to
    configure access policies for domain sub-resources, such as specific indexes and domain APIs, you must disable this
    property. Default is true. "indices.fielddata.cache.size": "80" - Note the use of a string rather than a boolean.
    Specifies the percentage of heap space allocate"""

    access_policies: Optional[str] = Field(default=UNSET, alias="AccessPolicies")
    """Identity and Access Management (IAM) access policy as a JSON-formatted string."""

    ip_address_type: Optional[IpAddressTypeOrStr] = Field(default=UNSET, alias="IPAddressType")
    """Specify either dual stack or IPv4 as your IP address type. Dual stack allows you to share domain resources across
    IPv4 and IPv6 address types, and is the recommended option. If your IP address type is currently set to dual stack,
    you can't change it."""

    log_publishing_options: Optional[dict[str, LogPublishingOption]] = Field(
        default=UNSET, alias="LogPublishingOptions"
    )
    """Options to publish OpenSearch logs to Amazon CloudWatch Logs."""

    encryption_at_rest_options: Optional[EncryptionAtRestOptions] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    domain_endpoint_options: Optional[DomainEndpointOptions] = Field(default=UNSET, alias="DomainEndpointOptions")
    node_to_node_encryption_options: Optional[NodeToNodeEncryptionOptions] = Field(
        default=UNSET, alias="NodeToNodeEncryptionOptions"
    )
    advanced_security_options: Optional[AdvancedSecurityOptionsInput] = Field(
        default=UNSET, alias="AdvancedSecurityOptions"
    )
    identity_center_options: Optional[IdentityCenterOptionsInput] = Field(default=UNSET, alias="IdentityCenterOptions")
    auto_tune_options: Optional[AutoTuneOptions] = Field(default=UNSET, alias="AutoTuneOptions")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """This flag, when set to True, specifies whether the UpdateDomain request should return the results of a dry run
    analysis without actually applying the change. A dry run determines what type of deployment the update will
    cause."""

    dry_run_mode: Optional[DryRunModeOrStr] = Field(default=UNSET, alias="DryRunMode")
    """The type of dry run to perform. Basic only returns the type of deployment (blue/green or dynamic) that the update
    will cause. Verbose runs an additional check to validate the changes you're making. For more information, see
    Validating a domain update."""

    off_peak_window_options: Optional[OffPeakWindowOptions] = Field(default=UNSET, alias="OffPeakWindowOptions")
    software_update_options: Optional[SoftwareUpdateOptions] = Field(default=UNSET, alias="SoftwareUpdateOptions")
    aiml_options: Optional[AimlOptionsInput] = Field(default=UNSET, alias="AIMLOptions")
    deployment_strategy_options: Optional[DeploymentStrategyOptions] = Field(
        default=UNSET, alias="DeploymentStrategyOptions"
    )
    automated_snapshot_pause_options: Optional[AutomatedSnapshotPauseRequestOptions] = Field(
        default=UNSET, alias="AutomatedSnapshotPauseOptions"
    )
    use_case: Optional[UseCaseOrStr] = Field(default=UNSET, alias="UseCase")
    """The primary use case for the domain. For valid values, see DomainUseCase."""

    engine_mode: Optional[EngineModeOrStr] = Field(default=UNSET, alias="EngineMode")
    """The engine mode for the domain. The engine mode can't be changed after the domain is created. For valid values,
    see EngineMode."""

    accepted_warnings: Optional[list[str]] = Field(default=UNSET, alias="AcceptedWarnings")
    """A list of advisory warning codes to accept for this configuration change. By default, any advisory warning blocks
    the change. Include the code of each warning you want to accept so the change can proceed. You can find warning
    codes in the ValidationFailures list returned by DescribeDomainChangeProgress and DescribeDryRunProgress. Critical
    validation failures cannot be accepted and always block the change. If you omit this parameter or pass an empty
    list, all warnings block the change. For more information, see Validating a domain update."""


class OpensearchDomainConfig202111RequestDict(TypedDict):
    cluster_config: NotRequired[ClusterConfigDict]
    ebs_options: NotRequired[EbsOptionsDict]
    snapshot_options: NotRequired[SnapshotOptionsDict]
    vpc_options: NotRequired[VpcOptionsDict]
    cognito_options: NotRequired[CognitoOptionsDict]
    advanced_options: NotRequired[dict[str, str]]
    access_policies: NotRequired[str]
    ip_address_type: NotRequired[IpAddressTypeOrStr]
    log_publishing_options: NotRequired[dict[str, LogPublishingOptionDict]]
    encryption_at_rest_options: NotRequired[EncryptionAtRestOptionsDict]
    domain_endpoint_options: NotRequired[DomainEndpointOptionsDict]
    node_to_node_encryption_options: NotRequired[NodeToNodeEncryptionOptionsDict]
    advanced_security_options: NotRequired[AdvancedSecurityOptionsInputDict]
    identity_center_options: NotRequired[IdentityCenterOptionsInputDict]
    auto_tune_options: NotRequired[AutoTuneOptionsDict]
    dry_run: NotRequired[bool]
    dry_run_mode: NotRequired[DryRunModeOrStr]
    off_peak_window_options: NotRequired[OffPeakWindowOptionsDict]
    software_update_options: NotRequired[SoftwareUpdateOptionsDict]
    aiml_options: NotRequired[AimlOptionsInputDict]
    deployment_strategy_options: NotRequired[DeploymentStrategyOptionsDict]
    automated_snapshot_pause_options: NotRequired[AutomatedSnapshotPauseRequestOptionsDict]
    use_case: NotRequired[UseCaseOrStr]
    engine_mode: NotRequired[EngineModeOrStr]
    accepted_warnings: NotRequired[list[str]]
