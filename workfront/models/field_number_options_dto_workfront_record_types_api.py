from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_field_number_options import CurrencyFieldNumberOptionsOrStr


class FieldNumberOptionsDtoWorkfrontRecordTypesApi(SdkBaseModel):
    precision: Optional[int] = UNSET
    allow_negatives: Optional[bool] = Field(default=UNSET, alias="allowNegatives")
    currency: Optional[CurrencyFieldNumberOptionsOrStr] = UNSET


class FieldNumberOptionsDtoWorkfrontRecordTypesApiDict(TypedDict):
    precision: NotRequired[int]
    allow_negatives: NotRequired[bool]
    currency: NotRequired[CurrencyFieldNumberOptionsOrStr]
