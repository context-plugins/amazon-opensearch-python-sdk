from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeInsight(str, Enum):
    """The type of the insight. Possible values are EVENT and RECOMMENDATION."""

    EVENT = "EVENT"
    RECOMMENDATION = "RECOMMENDATION"

    __str__ = str.__str__


TypeInsightOrStr: TypeAlias = Annotated[TypeInsight | str, open_enum_validator(TypeInsight)]
