from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FilterColoringRule(SdkBaseModel):
    id: Optional[str] = UNSET
    color: Optional[str] = UNSET
    applied_filters: Optional[list[Any]] = Field(default=UNSET, alias="appliedFilters")


class FilterColoringRuleDict(TypedDict):
    id: NotRequired[str]
    color: NotRequired[str]
    applied_filters: NotRequired[list[Any]]
