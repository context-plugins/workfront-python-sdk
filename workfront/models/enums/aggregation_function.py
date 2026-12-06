from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregationFunction(str, Enum):
    SUM = "SUM"
    AVG = "AVG"
    MIN = "MIN"
    MAX = "MAX"

    __str__ = str.__str__


AggregationFunctionOrStr: TypeAlias = Annotated[AggregationFunction | str, open_enum_validator(AggregationFunction)]
