from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RolesKey(str, Enum):
    """Specifies the attribute that contains the backend role identifier (such as group name or group ID) in IAM
    Identity Center."""

    GROUP_NAME = "GroupName"
    GROUP_ID = "GroupId"

    __str__ = str.__str__


RolesKeyOrStr: TypeAlias = Annotated[RolesKey | str, open_enum_validator(RolesKey)]
