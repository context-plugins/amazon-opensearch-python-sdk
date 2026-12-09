from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInsightFeedbackResponse(str, Enum):
    """The status of the feedback submission. Possible values are SUCCESS and ERROR."""

    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusInsightFeedbackResponseOrStr: TypeAlias = Annotated[
    StatusInsightFeedbackResponse | str, open_enum_validator(StatusInsightFeedbackResponse)
]
