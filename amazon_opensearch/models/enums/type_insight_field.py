from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeInsightField(str, Enum):
    """The type of the insight field. Possible values are text and metric."""

    TEXT = "text"
    METRIC = "metric"

    __str__ = str.__str__


TypeInsightFieldOrStr: TypeAlias = Annotated[TypeInsightField | str, open_enum_validator(TypeInsightField)]
