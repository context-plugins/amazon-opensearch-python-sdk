from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SubjectKey(str, Enum):
    """Specifies the attribute that contains the subject identifier (such as username, user ID, or email) in IAM
    Identity Center."""

    USER_NAME = "UserName"
    USER_ID = "UserId"
    EMAIL = "Email"

    __str__ = str.__str__


SubjectKeyOrStr: TypeAlias = Annotated[SubjectKey | str, open_enum_validator(SubjectKey)]
