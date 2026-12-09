from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DryRunResults(SdkBaseModel):
    deployment_type: Optional[str] = Field(default=UNSET, alias="DeploymentType")
    """Specifies the way in which OpenSearch Service will apply an update. Possible values are: Blue/Green - The update
    requires a blue/green deployment. DynamicUpdate - No blue/green deployment required Undetermined - The domain is in
    the middle of an update and can't predict the deployment type. Try again after the update is complete. None - The
    request doesn't include any configuration changes."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message corresponding to the deployment type."""


class DryRunResultsDict(TypedDict):
    deployment_type: NotRequired[str]
    message: NotRequired[str]
