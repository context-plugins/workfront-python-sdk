from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeWorkfrontPlanningApiVersion2ViewsApi(str, Enum):
    """Type of the view (TABLE, TIMELINE, CALENDAR, LIST, GALLERY)"""

    TABLE = "table"
    TIMELINE = "timeline"
    CALENDAR = "calendar"
    LIST = "list"
    GALLERY = "gallery"

    __str__ = str.__str__


TypeWorkfrontPlanningApiVersion2ViewsApiOrStr: TypeAlias = Annotated[
    TypeWorkfrontPlanningApiVersion2ViewsApi | str, open_enum_validator(TypeWorkfrontPlanningApiVersion2ViewsApi)
]
