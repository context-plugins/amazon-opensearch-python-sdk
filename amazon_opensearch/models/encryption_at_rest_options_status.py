from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .encryption_at_rest_options import EncryptionAtRestOptions, EncryptionAtRestOptionsDict
from .option_status import OptionStatus, OptionStatusDict


class EncryptionAtRestOptionsStatus(SdkBaseModel):
    options: EncryptionAtRestOptions = Field(alias="Options")
    status: OptionStatus = Field(alias="Status")


class EncryptionAtRestOptionsStatusDict(TypedDict):
    options: EncryptionAtRestOptionsDict
    status: OptionStatusDict
