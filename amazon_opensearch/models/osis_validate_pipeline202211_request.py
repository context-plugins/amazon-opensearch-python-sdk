from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OsisValidatePipeline202211Request(SdkBaseModel):
    pipeline_configuration_body: str = Field(alias="PipelineConfigurationBody")
    r"""The pipeline configuration in YAML format. The command accepts the pipeline configuration as a string or within
    a .yaml file. If you provide the configuration as a string, each new line must be escaped with \n."""


class OsisValidatePipeline202211RequestDict(TypedDict):
    pipeline_configuration_body: str
