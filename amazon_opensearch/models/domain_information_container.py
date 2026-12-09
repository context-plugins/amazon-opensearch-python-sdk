from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_domain_information import AwsDomainInformation, AwsDomainInformationDict


class DomainInformationContainer(SdkBaseModel):
    aws_domain_information: Optional[AwsDomainInformation] = Field(default=UNSET, alias="AWSDomainInformation")


class DomainInformationContainerDict(TypedDict):
    aws_domain_information: NotRequired[AwsDomainInformationDict]
