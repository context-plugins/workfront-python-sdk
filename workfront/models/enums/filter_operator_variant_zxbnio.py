from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilterOperatorVariantZxbnio(str, Enum):
    """Logical operator to combine conditions"""

    AND = "AND"
    OR = "OR"

    __str__ = str.__str__


FilterOperatorVariantZxbnioOrStr: TypeAlias = Annotated[
    FilterOperatorVariantZxbnio | str, open_enum_validator(FilterOperatorVariantZxbnio)
]
