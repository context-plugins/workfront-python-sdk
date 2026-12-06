from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pageable_object import PageableObject, PageableObjectDict
from .record_dto2 import RecordDto2, RecordDto2Dict
from .sort_object import SortObject, SortObjectDict


class PageRecordDtoRecordSearchPageDto(SdkBaseModel):
    """Paginated records matching the search criteria"""

    total_elements: Optional[int] = Field(default=UNSET, alias="totalElements")
    total_pages: Optional[int] = Field(default=UNSET, alias="totalPages")
    pageable: Optional[PageableObject] = UNSET
    first: Optional[bool] = UNSET
    last: Optional[bool] = UNSET
    size: Optional[int] = UNSET
    content: Optional[list[RecordDto2]] = UNSET
    number: Optional[int] = UNSET
    sort: Optional[SortObject] = UNSET
    number_of_elements: Optional[int] = Field(default=UNSET, alias="numberOfElements")
    empty: Optional[bool] = UNSET


class PageRecordDtoRecordSearchPageDtoDict(TypedDict):
    total_elements: NotRequired[int]
    total_pages: NotRequired[int]
    pageable: NotRequired[PageableObjectDict]
    first: NotRequired[bool]
    last: NotRequired[bool]
    size: NotRequired[int]
    content: NotRequired[list[RecordDto2Dict]]
    number: NotRequired[int]
    sort: NotRequired[SortObjectDict]
    number_of_elements: NotRequired[int]
    empty: NotRequired[bool]
