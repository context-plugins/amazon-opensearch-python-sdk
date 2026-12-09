from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TlsSecurityPolicyDomainEndpointOptions(str, Enum):
    """Specify the TLS security policy to apply to the HTTPS endpoint of the domain. The policy can be one of the
    following values: Policy-Min-TLS-1-0-2019-07: TLS security policy that supports TLS version 1.0 to TLS version 1.2
    Policy-Min-TLS-1-2-2019-07: TLS security policy that supports only TLS version 1.2 Policy-Min-TLS-1-2-PFS-2023-10:
    TLS security policy that supports TLS version 1.2 to TLS version 1.3 with perfect forward secrecy cipher suites
    Policy-Min-TLS-1-2-RFC9151-FIPS-2024-08: TLS security policy that supports TLS version 1.3 with FIPS
    Policy-Min-TLS-1-2-FIPS-PQ-2026-10: TLS security p"""

    POLICY_MIN_TLS_1_0_2019_07 = "Policy-Min-TLS-1-0-2019-07"
    POLICY_MIN_TLS_1_2_2019_07 = "Policy-Min-TLS-1-2-2019-07"
    POLICY_MIN_TLS_1_2_PFS_2023_10 = "Policy-Min-TLS-1-2-PFS-2023-10"
    POLICY_MIN_TLS_1_2_RFC9151_FIPS_2024_08 = "Policy-Min-TLS-1-2-RFC9151-FIPS-2024-08"
    POLICY_MIN_TLS_1_2_FIPS_PQ_2026_10 = "Policy-Min-TLS-1-2-FIPS-PQ-2026-10"

    __str__ = str.__str__


TlsSecurityPolicyDomainEndpointOptionsOrStr: TypeAlias = Annotated[
    TlsSecurityPolicyDomainEndpointOptions | str, open_enum_validator(TlsSecurityPolicyDomainEndpointOptions)
]
