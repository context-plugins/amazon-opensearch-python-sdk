from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.principal_type import PrincipalTypeOrStr
from .service_options import ServiceOptions, ServiceOptionsDict


class AuthorizedPrincipal(SdkBaseModel):
    principal_type: Optional[PrincipalTypeOrStr] = Field(default=UNSET, alias="PrincipalType")
    """The type of principal."""

    principal: Optional[str] = Field(default=UNSET, alias="Principal")
    """The IAM principal that is allowed access to the domain."""

    service_options: Optional[ServiceOptions] = Field(default=UNSET, alias="ServiceOptions")


class AuthorizedPrincipalDict(TypedDict):
    principal_type: NotRequired[PrincipalTypeOrStr]
    principal: NotRequired[str]
    service_options: NotRequired[ServiceOptionsDict]
