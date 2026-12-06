from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.return_type import ReturnTypeOrStr
from .field_date_options_field_formula_options_dto import (
    FieldDateOptionsFieldFormulaOptionsDto,
    FieldDateOptionsFieldFormulaOptionsDtoDict,
)
from .field_number_options_field_formula_options_dto import (
    FieldNumberOptionsFieldFormulaOptionsDto,
    FieldNumberOptionsFieldFormulaOptionsDtoDict,
)


class FieldFormulaOptionsDto(SdkBaseModel):
    """Formula field options"""

    formula: Optional[str] = UNSET
    """Formula expression"""

    return_type: Optional[ReturnTypeOrStr] = Field(default=UNSET, alias="returnType")
    """Return type of the formula"""

    number_options: Optional[FieldNumberOptionsFieldFormulaOptionsDto] = Field(default=UNSET, alias="numberOptions")
    """Number options for number-type formulas"""

    date_options: Optional[FieldDateOptionsFieldFormulaOptionsDto] = Field(default=UNSET, alias="dateOptions")
    """Date options for date-type formulas"""


class FieldFormulaOptionsDtoDict(TypedDict):
    formula: NotRequired[str]
    return_type: NotRequired[ReturnTypeOrStr]
    number_options: NotRequired[FieldNumberOptionsFieldFormulaOptionsDtoDict]
    date_options: NotRequired[FieldDateOptionsFieldFormulaOptionsDtoDict]
