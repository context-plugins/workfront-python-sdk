from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_field_number_options import CurrencyFieldNumberOptionsOrStr
from .enums.visualization_type_field_number_options import VisualizationTypeFieldNumberOptionsOrStr


class FieldNumberOptionsFieldFormulaOptionsDto(SdkBaseModel):
    """Number options for number-type formulas"""

    precision: Optional[int] = UNSET
    allow_negatives: Optional[bool] = Field(default=UNSET, alias="allowNegatives")
    currency: Optional[CurrencyFieldNumberOptionsOrStr] = UNSET
    visualization_type: Optional[VisualizationTypeFieldNumberOptionsOrStr] = Field(
        default=UNSET, alias="visualizationType"
    )


class FieldNumberOptionsFieldFormulaOptionsDtoDict(TypedDict):
    precision: NotRequired[int]
    allow_negatives: NotRequired[bool]
    currency: NotRequired[CurrencyFieldNumberOptionsOrStr]
    visualization_type: NotRequired[VisualizationTypeFieldNumberOptionsOrStr]
