from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_snapshot_pause_request_options import (
    AutomatedSnapshotPauseRequestOptions,
    AutomatedSnapshotPauseRequestOptionsDict,
)
from .deployment_strategy_options import DeploymentStrategyOptions, DeploymentStrategyOptionsDict
from .elasticsearch_cluster_config import ElasticsearchClusterConfig, ElasticsearchClusterConfigDict
from .enums.engine_mode_variant_honqya import EngineModeVariantHonqyaOrStr
from .enums.use_case_variant_hyrigb import UseCaseVariantHyrigbOrStr
from .es_advanced_security_options_input import EsAdvancedSecurityOptionsInput, EsAdvancedSecurityOptionsInputDict
from .es_auto_tune_options_input import EsAutoTuneOptionsInput, EsAutoTuneOptionsInputDict
from .es_cognito_options import EsCognitoOptions, EsCognitoOptionsDict
from .es_domain_endpoint_options import EsDomainEndpointOptions, EsDomainEndpointOptionsDict
from .es_ebs_options import EsEbsOptions, EsEbsOptionsDict
from .es_encryption_at_rest_options import EsEncryptionAtRestOptions, EsEncryptionAtRestOptionsDict
from .es_log_publishing_option import EsLogPublishingOption, EsLogPublishingOptionDict
from .es_node_to_node_encryption_options import EsNodeToNodeEncryptionOptions, EsNodeToNodeEncryptionOptionsDict
from .es_snapshot_options import EsSnapshotOptions, EsSnapshotOptionsDict
from .es_tag import EsTag, EsTagDict
from .es_vpc_options import EsVpcOptions, EsVpcOptionsDict


class EsDomain201511Request(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The name of the Elasticsearch domain that you are creating. Domain names are unique across the domains owned by
    an account within an AWS region. Domain names must start with a lowercase letter and can contain the following
    characters: a-z (lowercase), 0-9, and - (hyphen)."""

    elasticsearch_version: Optional[str] = Field(default=UNSET, alias="ElasticsearchVersion")
    """String of format X.Y to specify version for the Elasticsearch domain eg. "1.5" or "2.3". For more information,
    see Creating Elasticsearch Domains in the Amazon Elasticsearch Service Developer Guide."""

    elasticsearch_cluster_config: Optional[ElasticsearchClusterConfig] = Field(
        default=UNSET, alias="ElasticsearchClusterConfig"
    )
    ebs_options: Optional[EsEbsOptions] = Field(default=UNSET, alias="EBSOptions")
    access_policies: Optional[str] = Field(default=UNSET, alias="AccessPolicies")
    """IAM access policy as a JSON-formatted string."""

    snapshot_options: Optional[EsSnapshotOptions] = Field(default=UNSET, alias="SnapshotOptions")
    vpc_options: Optional[EsVpcOptions] = Field(default=UNSET, alias="VPCOptions")
    cognito_options: Optional[EsCognitoOptions] = Field(default=UNSET, alias="CognitoOptions")
    encryption_at_rest_options: Optional[EsEncryptionAtRestOptions] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    node_to_node_encryption_options: Optional[EsNodeToNodeEncryptionOptions] = Field(
        default=UNSET, alias="NodeToNodeEncryptionOptions"
    )
    advanced_options: Optional[dict[str, str]] = Field(default=UNSET, alias="AdvancedOptions")
    """Option to allow references to indices in an HTTP request body. Must be false when configuring access to
    individual sub-resources. By default, the value is true. See Configuration Advanced Options for more information."""

    log_publishing_options: Optional[dict[str, EsLogPublishingOption]] = Field(
        default=UNSET, alias="LogPublishingOptions"
    )
    """Map of LogType and LogPublishingOption, each containing options to publish a given type of Elasticsearch log."""

    domain_endpoint_options: Optional[EsDomainEndpointOptions] = Field(default=UNSET, alias="DomainEndpointOptions")
    advanced_security_options: Optional[EsAdvancedSecurityOptionsInput] = Field(
        default=UNSET, alias="AdvancedSecurityOptions"
    )
    auto_tune_options: Optional[EsAutoTuneOptionsInput] = Field(default=UNSET, alias="AutoTuneOptions")
    tag_list: Optional[list[EsTag]] = Field(default=UNSET, alias="TagList")
    """A list of Tag added during domain creation."""

    deployment_strategy_options: Optional[DeploymentStrategyOptions] = Field(
        default=UNSET, alias="DeploymentStrategyOptions"
    )
    automated_snapshot_pause_options: Optional[AutomatedSnapshotPauseRequestOptions] = Field(
        default=UNSET, alias="AutomatedSnapshotPauseOptions"
    )
    use_case: Optional[UseCaseVariantHyrigbOrStr] = Field(default=UNSET, alias="UseCase")
    """The primary use case for the domain. For valid values, see DomainUseCase."""

    engine_mode: Optional[EngineModeVariantHonqyaOrStr] = Field(default=UNSET, alias="EngineMode")
    """The engine mode for the domain. For valid values and requirements, see DomainEngineMode."""


class EsDomain201511RequestDict(TypedDict):
    domain_name: str
    elasticsearch_version: NotRequired[str]
    elasticsearch_cluster_config: NotRequired[ElasticsearchClusterConfigDict]
    ebs_options: NotRequired[EsEbsOptionsDict]
    access_policies: NotRequired[str]
    snapshot_options: NotRequired[EsSnapshotOptionsDict]
    vpc_options: NotRequired[EsVpcOptionsDict]
    cognito_options: NotRequired[EsCognitoOptionsDict]
    encryption_at_rest_options: NotRequired[EsEncryptionAtRestOptionsDict]
    node_to_node_encryption_options: NotRequired[EsNodeToNodeEncryptionOptionsDict]
    advanced_options: NotRequired[dict[str, str]]
    log_publishing_options: NotRequired[dict[str, EsLogPublishingOptionDict]]
    domain_endpoint_options: NotRequired[EsDomainEndpointOptionsDict]
    advanced_security_options: NotRequired[EsAdvancedSecurityOptionsInputDict]
    auto_tune_options: NotRequired[EsAutoTuneOptionsInputDict]
    tag_list: NotRequired[list[EsTagDict]]
    deployment_strategy_options: NotRequired[DeploymentStrategyOptionsDict]
    automated_snapshot_pause_options: NotRequired[AutomatedSnapshotPauseRequestOptionsDict]
    use_case: NotRequired[UseCaseVariantHyrigbOrStr]
    engine_mode: NotRequired[EngineModeVariantHonqyaOrStr]
