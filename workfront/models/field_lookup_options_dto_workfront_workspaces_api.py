from __future__ import annotations

from typing import TYPE_CHECKING

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel

if TYPE_CHECKING:
    from .field_dto_workfront_workspaces_api import FieldDtoWorkfrontWorkspacesApi, FieldDtoWorkfrontWorkspacesApiDict


class FieldLookupOptionsDtoWorkfrontWorkspacesApi(SdkBaseModel):
    reference_field_id: Optional[str] = Field(default=UNSET, alias="referenceFieldId")
    rollup: Optional[str] = UNSET
    source_field: Optional[FieldDtoWorkfrontWorkspacesApi] = Field(default=UNSET, alias="sourceField")


class FieldLookupOptionsDtoWorkfrontWorkspacesApiDict(TypedDict):
    reference_field_id: NotRequired[str]
    rollup: NotRequired[str]
    source_field: NotRequired[FieldDtoWorkfrontWorkspacesApiDict]
