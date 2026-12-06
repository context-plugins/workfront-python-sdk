from __future__ import annotations

from typing import TYPE_CHECKING, Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.filter_condition_variant_offuqr import FilterConditionVariantOffuqrOrStr
from .enums.filter_operator_variant_zxbnio import FilterOperatorVariantZxbnioOrStr

if TYPE_CHECKING:
    from .unions.filter_node_dto import FilterNodeDto, FilterNodeDtoDict


class FilterGroupDto(SdkBaseModel):
    """A group of filter conditions combined with a logical operator (AND/OR). Supports recursive nesting for complex
    filter logic."""

    field_id: str = Field(alias="fieldId")
    """ID or alias of the field to filter on"""

    condition: FilterConditionVariantOffuqrOrStr
    """Filter condition to apply"""

    value: Optional[Any] = UNSET
    """Value to compare against. Omit for unary conditions (IS_EMPTY, IS_NOT_EMPTY). Use an array for range conditions
    (IS_BETWEEN) or multi-value conditions (IS_ANY_OF). For People fields (USER, CREATED_BY, UPDATED_BY, APPROVED_BY),
    by default plain string values are interpreted as Adobe IMS user IDs when the customer is IMS-migrated; otherwise
    they are interpreted as Workfront user IDs. To explicitly set the ID type and avoid ambiguity, pass a typed object
    such as {"id":"63e3b13000078c1795146248182d15dc","idType":"WF"} (use "idType":"IMS" for Adobe IMS IDs)."""

    match_external_id: Optional[bool] = Field(default=UNSET, alias="matchExternalId")
    """When true, values for REFERENCE fields are treated as external connection IDs and resolved to internal record IDs
    before the search executes. Only valid for external REFERENCE fields (isExternal=true)."""

    operator: FilterOperatorVariantZxbnioOrStr
    """Logical operator to combine conditions"""

    conditions: list[FilterNodeDto]
    """List of filter nodes: leaf conditions or nested groups"""


class FilterGroupDtoDict(TypedDict):
    field_id: str
    condition: FilterConditionVariantOffuqrOrStr
    value: NotRequired[Any]
    match_external_id: NotRequired[bool]
    operator: FilterOperatorVariantZxbnioOrStr
    conditions: list[FilterNodeDtoDict]
