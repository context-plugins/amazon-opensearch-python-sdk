from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeInsightEntity(str, Enum):
    """The type of the entity. Possible values are Account and DomainName."""

    ACCOUNT = "Account"
    DOMAIN_NAME = "DomainName"

    __str__ = str.__str__


TypeInsightEntityOrStr: TypeAlias = Annotated[TypeInsightEntity | str, open_enum_validator(TypeInsightEntity)]
