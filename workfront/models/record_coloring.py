from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.selected import SelectedOrStr
from .filter_coloring_rule import FilterColoringRule, FilterColoringRuleDict


class RecordColoring(SdkBaseModel):
    selected: Optional[SelectedOrStr] = UNSET
    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    highlight_full_row: Optional[bool] = Field(default=UNSET, alias="highlightFullRow")
    filter_coloring_rules: Optional[list[FilterColoringRule]] = Field(default=UNSET, alias="filterColoringRules")


class RecordColoringDict(TypedDict):
    selected: NotRequired[SelectedOrStr]
    field_id: NotRequired[str]
    highlight_full_row: NotRequired[bool]
    filter_coloring_rules: NotRequired[list[FilterColoringRuleDict]]
