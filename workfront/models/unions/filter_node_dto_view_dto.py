from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..filter_condition_dto import FilterConditionDto, FilterConditionDtoDict
from ..filter_group_dto import FilterGroupDto, FilterGroupDtoDict

FilterNodeDtoViewDto: TypeAlias = Annotated[
    FilterConditionDto | FilterGroupDto | Unknown, Field(union_mode="left_to_right")
]
"""A node in the filter tree: either a leaf condition or a nested group"""

FilterNodeDtoViewDtoDict: TypeAlias = FilterConditionDtoDict | FilterGroupDtoDict
