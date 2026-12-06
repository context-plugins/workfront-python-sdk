from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilterConditionVariantOffuqr(str, Enum):
    """Filter condition to apply"""

    CONTAINS = "CONTAINS"
    DOES_NOT_CONTAIN = "DOES_NOT_CONTAIN"
    IS = "IS"
    IS_NOT = "IS_NOT"
    IS_EMPTY = "IS_EMPTY"
    IS_NOT_EMPTY = "IS_NOT_EMPTY"
    GREATER_THAN = "GREATER_THAN"
    GREATER_THAN_OR_EQUAL = "GREATER_THAN_OR_EQUAL"
    LESS_THAN = "LESS_THAN"
    LESS_THAN_OR_EQUAL = "LESS_THAN_OR_EQUAL"
    IS_AFTER = "IS_AFTER"
    IS_BEFORE = "IS_BEFORE"
    IS_BETWEEN = "IS_BETWEEN"
    IS_NOT_BETWEEN = "IS_NOT_BETWEEN"
    IS_ANY_OF = "IS_ANY_OF"
    IS_NONE_OF = "IS_NONE_OF"
    HAS_ANY_OF = "HAS_ANY_OF"
    HAS_ALL_OF = "HAS_ALL_OF"
    HAS_NONE_OF = "HAS_NONE_OF"
    IS_EXACTLY = "IS_EXACTLY"

    __str__ = str.__str__


FilterConditionVariantOffuqrOrStr: TypeAlias = Annotated[
    FilterConditionVariantOffuqr | str, open_enum_validator(FilterConditionVariantOffuqr)
]
