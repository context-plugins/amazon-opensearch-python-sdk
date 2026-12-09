from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .elasticsearch_cluster_config import ElasticsearchClusterConfig, ElasticsearchClusterConfigDict
from .es_option_status import EsOptionStatus, EsOptionStatusDict


class ElasticsearchClusterConfigStatus(SdkBaseModel):
    options: ElasticsearchClusterConfig = Field(alias="Options")
    status: EsOptionStatus = Field(alias="Status")


class ElasticsearchClusterConfigStatusDict(TypedDict):
    options: ElasticsearchClusterConfigDict
    status: EsOptionStatusDict
