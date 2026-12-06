from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Connection(str, Enum):
    """External connection type"""

    WORKFRONT = "WORKFRONT"
    BRAND = "BRAND"
    AEM = "AEM"
    INTAKE = "INTAKE"

    __str__ = str.__str__


ConnectionOrStr: TypeAlias = Annotated[Connection | str, open_enum_validator(Connection)]
