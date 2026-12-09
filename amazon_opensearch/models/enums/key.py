from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Key(str, Enum):
    """The configuration item to set, such as the admin role for the OpenSearch application."""

    OPENSEARCH_DASHBOARDS_DASHBOARD_ADMIN_USERS = "opensearchDashboards.dashboardAdmin.users"
    OPENSEARCH_DASHBOARDS_DASHBOARD_ADMIN_GROUPS = "opensearchDashboards.dashboardAdmin.groups"

    __str__ = str.__str__


KeyOrStr: TypeAlias = Annotated[Key | str, open_enum_validator(Key)]
