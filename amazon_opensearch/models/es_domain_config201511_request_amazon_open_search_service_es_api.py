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
from .es_auto_tune_options_amazon_open_search_service_es_api import (
    EsAutoTuneOptionsAmazonOpenSearchServiceEsApi,
    EsAutoTuneOptionsAmazonOpenSearchServiceEsApiDict,
)
from .es_cognito_options import EsCognitoOptions, EsCognitoOptionsDict
from .es_domain_endpoint_options import EsDomainEndpointOptions, EsDomainEndpointOptionsDict
from .es_ebs_options import EsEbsOptions, EsEbsOptionsDict
from .es_encryption_at_rest_options import EsEncryptionAtRestOptions, EsEncryptionAtRestOptionsDict
from .es_log_publishing_option import EsLogPublishingOption, EsLogPublishingOptionDict
from .es_node_to_node_encryption_options import EsNodeToNodeEncryptionOptions, EsNodeToNodeEncryptionOptionsDict
from .es_snapshot_options import EsSnapshotOptions, EsSnapshotOptionsDict
from .es_vpc_options import EsVpcOptions, EsVpcOptionsDict


class EsDomainConfig201511RequestAmazonOpenSearchServiceEsApi(SdkBaseModel):
    elasticsearch_cluster_config: Optional[ElasticsearchClusterConfig] = Field(
        default=UNSET, alias="ElasticsearchClusterConfig"
    )
    ebs_options: Optional[EsEbsOptions] = Field(default=UNSET, alias="EBSOptions")
    snapshot_options: Optional[EsSnapshotOptions] = Field(default=UNSET, alias="SnapshotOptions")
    vpc_options: Optional[EsVpcOptions] = Field(default=UNSET, alias="VPCOptions")
    cognito_options: Optional[EsCognitoOptions] = Field(default=UNSET, alias="CognitoOptions")
    advanced_options: Optional[dict[str, str]] = Field(default=UNSET, alias="AdvancedOptions")
    """Modifies the advanced option to allow references to indices in an HTTP request body. Must be false when
    configuring access to individual sub-resources. By default, the value is true. See Configuration Advanced Options
    for more information."""

    access_policies: Optional[str] = Field(default=UNSET, alias="AccessPolicies")
    """IAM access policy as a JSON-formatted string."""

    log_publishing_options: Optional[dict[str, EsLogPublishingOption]] = Field(
        default=UNSET, alias="LogPublishingOptions"
    )
    """Map of LogType and LogPublishingOption, each containing options to publish a given type of Elasticsearch log."""

    domain_endpoint_options: Optional[EsDomainEndpointOptions] = Field(default=UNSET, alias="DomainEndpointOptions")
    advanced_security_options: Optional[EsAdvancedSecurityOptionsInput] = Field(
        default=UNSET, alias="AdvancedSecurityOptions"
    )
    node_to_node_encryption_options: Optional[EsNodeToNodeEncryptionOptions] = Field(
        default=UNSET, alias="NodeToNodeEncryptionOptions"
    )
    encryption_at_rest_options: Optional[EsEncryptionAtRestOptions] = Field(
        default=UNSET, alias="EncryptionAtRestOptions"
    )
    auto_tune_options: Optional[EsAutoTuneOptionsAmazonOpenSearchServiceEsApi] = Field(
        default=UNSET, alias="AutoTuneOptions"
    )
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """This flag, when set to True, specifies whether the UpdateElasticsearchDomain request should return the results of
    validation checks without actually applying the change. This flag, when set to True, specifies the deployment
    mechanism through which the update shall be applied on the domain. This will not actually perform the Update."""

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


class EsDomainConfig201511RequestAmazonOpenSearchServiceEsApiDict(TypedDict):
    elasticsearch_cluster_config: NotRequired[ElasticsearchClusterConfigDict]
    ebs_options: NotRequired[EsEbsOptionsDict]
    snapshot_options: NotRequired[EsSnapshotOptionsDict]
    vpc_options: NotRequired[EsVpcOptionsDict]
    cognito_options: NotRequired[EsCognitoOptionsDict]
    advanced_options: NotRequired[dict[str, str]]
    access_policies: NotRequired[str]
    log_publishing_options: NotRequired[dict[str, EsLogPublishingOptionDict]]
    domain_endpoint_options: NotRequired[EsDomainEndpointOptionsDict]
    advanced_security_options: NotRequired[EsAdvancedSecurityOptionsInputDict]
    node_to_node_encryption_options: NotRequired[EsNodeToNodeEncryptionOptionsDict]
    encryption_at_rest_options: NotRequired[EsEncryptionAtRestOptionsDict]
    auto_tune_options: NotRequired[EsAutoTuneOptionsAmazonOpenSearchServiceEsApiDict]
    dry_run: NotRequired[bool]
    deployment_strategy_options: NotRequired[DeploymentStrategyOptionsDict]
    automated_snapshot_pause_options: NotRequired[AutomatedSnapshotPauseRequestOptionsDict]
    use_case: NotRequired[UseCaseVariantHyrigbOrStr]
    engine_mode: NotRequired[EngineModeVariantHonqyaOrStr]
