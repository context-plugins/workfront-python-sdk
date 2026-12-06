from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilterOperator(str, Enum):
    """Logical operator for combining filter conditions"""

    AND = "AND"
    OR = "OR"

    __str__ = str.__str__


FilterOperatorOrStr: TypeAlias = Annotated[FilterOperator | str, open_enum_validator(FilterOperator)]
