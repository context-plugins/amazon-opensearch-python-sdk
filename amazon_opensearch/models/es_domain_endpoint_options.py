from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tls_security_policy_es_domain_endpoint_options import TlsSecurityPolicyEsDomainEndpointOptionsOrStr


class EsDomainEndpointOptions(SdkBaseModel):
    enforce_https: Optional[bool] = Field(default=UNSET, alias="EnforceHTTPS")
    """Specify if only HTTPS endpoint should be enabled for the Elasticsearch domain."""

    tls_security_policy: Optional[TlsSecurityPolicyEsDomainEndpointOptionsOrStr] = Field(
        default=UNSET, alias="TLSSecurityPolicy"
    )
    """Specify the TLS security policy that needs to be applied to the HTTPS endpoint of Elasticsearch domain. It can be
    one of the following values: Policy-Min-TLS-1-0-2019-07: TLS security policy that supports TLS version 1.0 to TLS
    version 1.2 Policy-Min-TLS-1-2-2019-07: TLS security policy that supports only TLS version 1.2
    Policy-Min-TLS-1-2-PFS-2023-10: TLS security policy that supports TLS version 1.2 to TLS version 1.3 with perfect
    forward secrecy cipher suites Policy-Min-TLS-1-2-RFC9151-FIPS-2024-08: TLS security policy that supports TLS version
    1.3 with FIPS"""

    custom_endpoint_enabled: Optional[bool] = Field(default=UNSET, alias="CustomEndpointEnabled")
    """Specify if custom endpoint should be enabled for the Elasticsearch domain."""

    custom_endpoint: Optional[str] = Field(default=UNSET, alias="CustomEndpoint")
    """Specify the fully qualified domain for your custom endpoint."""

    custom_endpoint_certificate_arn: Optional[str] = Field(default=UNSET, alias="CustomEndpointCertificateArn")
    """Specify ACM certificate ARN for your custom endpoint."""


class EsDomainEndpointOptionsDict(TypedDict):
    enforce_https: NotRequired[bool]
    tls_security_policy: NotRequired[TlsSecurityPolicyEsDomainEndpointOptionsOrStr]
    custom_endpoint_enabled: NotRequired[bool]
    custom_endpoint: NotRequired[str]
    custom_endpoint_certificate_arn: NotRequired[str]
