from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category_diff_result import CategoryDiffResult, CategoryDiffResultDict


class CompareDomainConfigurationResponse(SdkBaseModel):
    source_domain_arn: Optional[str] = Field(default=UNSET, alias="SourceDomainArn")
    """The Amazon Resource Name (ARN) of the domain that was compared from."""

    target_domain_arn: Optional[str] = Field(default=UNSET, alias="TargetDomainArn")
    """The Amazon Resource Name (ARN) of the domain that was compared against."""

    categories: Optional[dict[str, CategoryDiffResult]] = Field(default=UNSET, alias="Categories")
    """The comparison result for each category you requested, keyed by category name."""


class CompareDomainConfigurationResponseDict(TypedDict):
    source_domain_arn: NotRequired[str]
    target_domain_arn: NotRequired[str]
    categories: NotRequired[dict[str, CategoryDiffResultDict]]
