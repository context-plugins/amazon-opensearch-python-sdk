from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EsDryRunResults(SdkBaseModel):
    deployment_type: Optional[str] = Field(default=UNSET, alias="DeploymentType")
    """Specifies the deployment mechanism through which the update shall be applied on the domain. Possible responses
    are Blue/Green (The update will require a blue/green deployment.) DynamicUpdate (The update can be applied in-place
    without a Blue/Green deployment required.) Undetermined (The domain is undergoing an update which needs to complete
    before the deployment type can be predicted.) None (The configuration change matches the current configuration and
    will not result in any update.)"""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Contains an optional message associated with the DryRunResults."""


class EsDryRunResultsDict(TypedDict):
    deployment_type: NotRequired[str]
    message: NotRequired[str]
