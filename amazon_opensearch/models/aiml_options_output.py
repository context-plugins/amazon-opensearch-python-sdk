from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .natural_language_query_generation_options_output import (
    NaturalLanguageQueryGenerationOptionsOutput,
    NaturalLanguageQueryGenerationOptionsOutputDict,
)
from .s3_vectors_engine import S3VectorsEngine, S3VectorsEngineDict
from .serverless_vector_acceleration import ServerlessVectorAcceleration, ServerlessVectorAccelerationDict


class AimlOptionsOutput(SdkBaseModel):
    natural_language_query_generation_options: Optional[NaturalLanguageQueryGenerationOptionsOutput] = Field(
        default=UNSET, alias="NaturalLanguageQueryGenerationOptions"
    )
    s3_vectors_engine: Optional[S3VectorsEngine] = Field(default=UNSET, alias="S3VectorsEngine")
    serverless_vector_acceleration: Optional[ServerlessVectorAcceleration] = Field(
        default=UNSET, alias="ServerlessVectorAcceleration"
    )


class AimlOptionsOutputDict(TypedDict):
    natural_language_query_generation_options: NotRequired[NaturalLanguageQueryGenerationOptionsOutputDict]
    s3_vectors_engine: NotRequired[S3VectorsEngineDict]
    serverless_vector_acceleration: NotRequired[ServerlessVectorAccelerationDict]
