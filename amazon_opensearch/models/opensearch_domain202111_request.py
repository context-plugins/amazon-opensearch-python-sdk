from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .advanced_security_options_input import AdvancedSecurityOptionsInput, AdvancedSecurityOptionsInputDict
from .aiml_options_input import AimlOptionsInput, AimlOptionsInputDict
from .auto_tune_options_input import AutoTuneOptionsInput, AutoTuneOptionsInputDict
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
from .enums.engine_mode_opensearch_domain202111_request import EngineModeOpensearchDomain202111RequestOrStr
from .enums.ip_address_type_opensearch_domain202111_request import IpAddressTypeOpensearchDomain202111RequestOrStr
from .enums.use_case_opensearch_domain202111_request import UseCaseOpensearchDomain202111RequestOrStr
from .identity_center_options_input import IdentityCenterOptionsInput, IdentityCenterOptionsInputDict
from .log_publishing_option import LogPublishingOption, LogPublishingOptionDict
from .node_to_node_encryption_options import NodeToNodeEncryptionOptions, NodeToNodeEncryptionOptionsDict
from .off_peak_window_options import OffPeakWindowOptions, OffPeakWindowOptionsDict
from .snapshot_options import SnapshotOptions, SnapshotOptionsDict
from .software_update_options import SoftwareUpdateOptions, SoftwareUpdateOptionsDict
from .tag_model import TagModel, TagModelDict
from .vpc_options import VpcOptions, VpcOptionsDict


class OpensearchDomain202111Request(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """Name of the OpenSearch Service domain to create. Domain names are unique across the domains owned by an account
    within an Amazon Web Services Region."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """String of format Elasticsearch_X.Y or OpenSearch_X.Y to specify the engine version for the OpenSearch Service
    domain. For example, OpenSearch_1.0 or Elasticsearch_7.9. For more information, see Creating and managing Amazon
    OpenSearch Service domains."""

    cluster_config: Optional[ClusterConfig] = Field(default=UNSET, alias="ClusterConfig")
    ebs_options: Optional[EbsOptions] = Field(default=UNSET, alias="EBSOptions")
    access_policies: Optional[str] = Field(default=UNSET, alias="AccessPolicies")
    """Identity and Access Management (IAM) policy document specifying the access policies for the new domain."""

    ip_address_type: Optional[IpAddressTypeOpensearchDomain202111RequestOrStr] = Field(
        default=UNSET, alias="IPAddressType"
    )
    """Specify either dual stack or IPv4 as your IP address type. Dual stack allows you to share domain resources across
    IPv4 and IPv6 address types, and is the recommended option. If you set your IP address type to dual stack, you can't
    change your address type later."""

    snapshot_options: Optional[SnapshotOptions] = Field(default=UNSET, alias="SnapshotOptions")
    vpc_options: Optional[VpcOptions] = Field(default=UNSET, alias="VPCOptions")
    cognito_options: Optional[CognitoOptions] = Field(default=UNSET, alias="CognitoOptions")
    encryption_at_rest_options: Optional[EncryptionAtRestOptions] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    node_to_node_encryption_options: Optional[NodeToNodeEncryptionOptions] = Field(
        default=UNSET, alias="NodeToNodeEncryptionOptions"
    )
    advanced_options: Optional[dict[str, str]] = Field(default=UNSET, alias="AdvancedOptions")
    """Key-value pairs to specify advanced configuration options. The following key-value pairs are supported:
    "rest.action.multi.allow_explicit_index": "true" | "false" - Note the use of a string rather than a boolean.
    Specifies whether explicit references to indexes are allowed inside the body of HTTP requests. If you want to
    configure access policies for domain sub-resources, such as specific indexes and domain APIs, you must disable this
    property. Default is true. "indices.fielddata.cache.size": "80" - Note the use of a string rather than a boolean.
    Specifies the percentage of heap space allocate"""

    log_publishing_options: Optional[dict[str, LogPublishingOption]] = Field(
        default=UNSET, alias="LogPublishingOptions"
    )
    """Key-value pairs to configure log publishing."""

    domain_endpoint_options: Optional[DomainEndpointOptions] = Field(default=UNSET, alias="DomainEndpointOptions")
    advanced_security_options: Optional[AdvancedSecurityOptionsInput] = Field(
        default=UNSET, alias="AdvancedSecurityOptions"
    )
    identity_center_options: Optional[IdentityCenterOptionsInput] = Field(default=UNSET, alias="IdentityCenterOptions")
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """List of tags to add to the domain upon creation."""

    auto_tune_options: Optional[AutoTuneOptionsInput] = Field(default=UNSET, alias="AutoTuneOptions")
    off_peak_window_options: Optional[OffPeakWindowOptions] = Field(default=UNSET, alias="OffPeakWindowOptions")
    software_update_options: Optional[SoftwareUpdateOptions] = Field(default=UNSET, alias="SoftwareUpdateOptions")
    aiml_options: Optional[AimlOptionsInput] = Field(default=UNSET, alias="AIMLOptions")
    deployment_strategy_options: Optional[DeploymentStrategyOptions] = Field(
        default=UNSET, alias="DeploymentStrategyOptions"
    )
    automated_snapshot_pause_options: Optional[AutomatedSnapshotPauseRequestOptions] = Field(
        default=UNSET, alias="AutomatedSnapshotPauseOptions"
    )
    use_case: Optional[UseCaseOpensearchDomain202111RequestOrStr] = Field(default=UNSET, alias="UseCase")
    """The primary use case for the domain. For valid values, see DomainUseCase."""

    engine_mode: Optional[EngineModeOpensearchDomain202111RequestOrStr] = Field(default=UNSET, alias="EngineMode")
    """The engine mode for the domain. For valid values and requirements, see EngineMode."""


class OpensearchDomain202111RequestDict(TypedDict):
    domain_name: str
    engine_version: NotRequired[str]
    cluster_config: NotRequired[ClusterConfigDict]
    ebs_options: NotRequired[EbsOptionsDict]
    access_policies: NotRequired[str]
    ip_address_type: NotRequired[IpAddressTypeOpensearchDomain202111RequestOrStr]
    snapshot_options: NotRequired[SnapshotOptionsDict]
    vpc_options: NotRequired[VpcOptionsDict]
    cognito_options: NotRequired[CognitoOptionsDict]
    encryption_at_rest_options: NotRequired[EncryptionAtRestOptionsDict]
    node_to_node_encryption_options: NotRequired[NodeToNodeEncryptionOptionsDict]
    advanced_options: NotRequired[dict[str, str]]
    log_publishing_options: NotRequired[dict[str, LogPublishingOptionDict]]
    domain_endpoint_options: NotRequired[DomainEndpointOptionsDict]
    advanced_security_options: NotRequired[AdvancedSecurityOptionsInputDict]
    identity_center_options: NotRequired[IdentityCenterOptionsInputDict]
    tag_list: NotRequired[list[TagModelDict]]
    auto_tune_options: NotRequired[AutoTuneOptionsInputDict]
    off_peak_window_options: NotRequired[OffPeakWindowOptionsDict]
    software_update_options: NotRequired[SoftwareUpdateOptionsDict]
    aiml_options: NotRequired[AimlOptionsInputDict]
    deployment_strategy_options: NotRequired[DeploymentStrategyOptionsDict]
    automated_snapshot_pause_options: NotRequired[AutomatedSnapshotPauseRequestOptionsDict]
    use_case: NotRequired[UseCaseOpensearchDomain202111RequestOrStr]
    engine_mode: NotRequired[EngineModeOpensearchDomain202111RequestOrStr]
