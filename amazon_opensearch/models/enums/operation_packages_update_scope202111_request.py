from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationPackagesUpdateScope202111Request(str, Enum):
    """The operation to perform on the package scope (e.g., add/remove/override users)."""

    ADD = "ADD"
    OVERRIDE = "OVERRIDE"
    REMOVE = "REMOVE"

    __str__ = str.__str__


OperationPackagesUpdateScope202111RequestOrStr: TypeAlias = Annotated[
    OperationPackagesUpdateScope202111Request | str, open_enum_validator(OperationPackagesUpdateScope202111Request)
]
