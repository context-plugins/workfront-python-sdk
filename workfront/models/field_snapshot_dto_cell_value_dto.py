from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_date_options_dto_field_snapshot_dto import (
    FieldDateOptionsDtoFieldSnapshotDto,
    FieldDateOptionsDtoFieldSnapshotDtoDict,
)
from .field_number_options_dto_field_snapshot_dto import (
    FieldNumberOptionsDtoFieldSnapshotDto,
    FieldNumberOptionsDtoFieldSnapshotDtoDict,
)
from .field_option_dto import FieldOptionDto, FieldOptionDtoDict
from .field_user_options_dto_field_snapshot_dto import (
    FieldUserOptionsDtoFieldSnapshotDto,
    FieldUserOptionsDtoFieldSnapshotDtoDict,
)


class FieldSnapshotDtoCellValueDto(SdkBaseModel):
    """Snapshot of the field metadata at the time of the change"""

    id: Optional[str] = UNSET
    """ID of the field"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Type of the field"""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Display name of the field"""

    description: Optional[str] = UNSET
    """Description of the field"""

    has_error: Optional[bool] = Field(default=UNSET, alias="hasError")
    """Whether the field has a configuration error"""

    options: Optional[list[FieldOptionDto]] = UNSET
    """Options for single-select or multi-select fields"""

    date_options: Optional[FieldDateOptionsDtoFieldSnapshotDto] = Field(default=UNSET, alias="dateOptions")
    """Date-specific configuration options"""

    number_options: Optional[FieldNumberOptionsDtoFieldSnapshotDto] = Field(default=UNSET, alias="numberOptions")
    """Number-specific configuration options"""

    user_options: Optional[FieldUserOptionsDtoFieldSnapshotDto] = Field(default=UNSET, alias="userOptions")
    """User-specific configuration options"""


class FieldSnapshotDtoCellValueDtoDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
    has_error: NotRequired[bool]
    options: NotRequired[list[FieldOptionDtoDict]]
    date_options: NotRequired[FieldDateOptionsDtoFieldSnapshotDtoDict]
    number_options: NotRequired[FieldNumberOptionsDtoFieldSnapshotDtoDict]
    user_options: NotRequired[FieldUserOptionsDtoFieldSnapshotDtoDict]
