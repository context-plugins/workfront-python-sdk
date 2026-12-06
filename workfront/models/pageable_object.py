from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sort_object import SortObject, SortObjectDict


class PageableObject(SdkBaseModel):
    paged: Optional[bool] = UNSET
    page_size: Optional[int] = Field(default=UNSET, alias="pageSize")
    page_number: Optional[int] = Field(default=UNSET, alias="pageNumber")
    offset: Optional[int] = UNSET
    sort: Optional[SortObject] = UNSET
    unpaged: Optional[bool] = UNSET


class PageableObjectDict(TypedDict):
    paged: NotRequired[bool]
    page_size: NotRequired[int]
    page_number: NotRequired[int]
    offset: NotRequired[int]
    sort: NotRequired[SortObjectDict]
    unpaged: NotRequired[bool]
