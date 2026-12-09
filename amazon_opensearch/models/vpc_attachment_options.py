from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcAttachmentOptions(SdkBaseModel):
    attach_to_vpc: bool = Field(alias="AttachToVpc")
    """Whether a VPC is attached to the pipeline."""

    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The CIDR block to be reserved for OpenSearch Ingestion to create elastic network interfaces (ENIs)."""


class VpcAttachmentOptionsDict(TypedDict):
    attach_to_vpc: bool
    cidr_block: NotRequired[str]
