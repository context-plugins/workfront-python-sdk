from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency import CurrencyOrStr
from .enums.visualization_type import VisualizationTypeOrStr


class FieldNumberOptionsDtoFieldSnapshotDto(SdkBaseModel):
    """Number-specific configuration options"""

    precision: Optional[int] = UNSET
    """Decimal places (0-4)"""

    allow_negatives: Optional[bool] = Field(default=UNSET, alias="allowNegatives")
    """Whether negative values are allowed"""

    currency: Optional[CurrencyOrStr] = UNSET
    """Currency code (e.g. USD, EUR, GBP); only for currency fields"""

    visualization_type: Optional[VisualizationTypeOrStr] = Field(default=UNSET, alias="visualizationType")
    """Display format: TEXT (default), PROGRESS_BAR, or PROGRESS_CIRCLE"""


class FieldNumberOptionsDtoFieldSnapshotDtoDict(TypedDict):
    precision: NotRequired[int]
    allow_negatives: NotRequired[bool]
    currency: NotRequired[CurrencyOrStr]
    visualization_type: NotRequired[VisualizationTypeOrStr]
