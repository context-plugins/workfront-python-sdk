from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.aggregation_function import AggregationFunctionOrStr


class ColumnMetadata(SdkBaseModel):
    width: Optional[int] = UNSET
    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    visibility: Optional[bool] = UNSET
    aggregation_function: Optional[AggregationFunctionOrStr] = Field(default=UNSET, alias="aggregationFunction")


class ColumnMetadataDict(TypedDict):
    width: NotRequired[int]
    field_id: NotRequired[str]
    visibility: NotRequired[bool]
    aggregation_function: NotRequired[AggregationFunctionOrStr]
