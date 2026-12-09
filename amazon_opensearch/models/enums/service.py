from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Service(str, Enum):
    """The Amazon Web Services service SP to grant access to."""

    APPLICATION_OPENSEARCHSERVICE_AMAZONAWS_COM = "application.opensearchservice.amazonaws.com"

    __str__ = str.__str__


ServiceOrStr: TypeAlias = Annotated[Service | str, open_enum_validator(Service)]
