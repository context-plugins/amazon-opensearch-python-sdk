from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tls_security_policy_domain_endpoint_options import TlsSecurityPolicyDomainEndpointOptionsOrStr


class DomainEndpointOptionsAmazonOpenSearchServiceEsApi(SdkBaseModel):
    enforce_https: Optional[bool] = Field(default=UNSET, alias="EnforceHTTPS")
    """True to require that all traffic to the domain arrive over HTTPS."""

    tls_security_policy: Optional[TlsSecurityPolicyDomainEndpointOptionsOrStr] = Field(
        default=UNSET, alias="TLSSecurityPolicy"
    )
    """Specify the TLS security policy to apply to the HTTPS endpoint of the domain. The policy can be one of the
    following values: Policy-Min-TLS-1-0-2019-07: TLS security policy that supports TLS version 1.0 to TLS version 1.2
    Policy-Min-TLS-1-2-2019-07: TLS security policy that supports only TLS version 1.2 Policy-Min-TLS-1-2-PFS-2023-10:
    TLS security policy that supports TLS version 1.2 to TLS version 1.3 with perfect forward secrecy cipher suites
    Policy-Min-TLS-1-2-RFC9151-FIPS-2024-08: TLS security policy that supports TLS version 1.3 with FIPS
    Policy-Min-TLS-1-2-FIPS-PQ-2026-10: TLS security p"""

    custom_endpoint_enabled: Optional[bool] = Field(default=UNSET, alias="CustomEndpointEnabled")
    """Whether to enable a custom endpoint for the domain."""

    custom_endpoint: Optional[str] = Field(default=UNSET, alias="CustomEndpoint")
    """The fully qualified URL for the custom endpoint."""

    custom_endpoint_certificate_arn: Optional[str] = Field(default=UNSET, alias="CustomEndpointCertificateArn")
    """The ARN for your security certificate, managed in Amazon Web Services Certificate Manager (ACM)."""


class DomainEndpointOptionsAmazonOpenSearchServiceEsApiDict(TypedDict):
    enforce_https: NotRequired[bool]
    tls_security_policy: NotRequired[TlsSecurityPolicyDomainEndpointOptionsOrStr]
    custom_endpoint_enabled: NotRequired[bool]
    custom_endpoint: NotRequired[str]
    custom_endpoint_certificate_arn: NotRequired[str]
