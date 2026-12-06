from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coloring_view_metadata_dto import ColoringViewMetadataDto, ColoringViewMetadataDtoDict
from .column_metadata import ColumnMetadata, ColumnMetadataDict
from .dynamic_field_metadata_dto import DynamicFieldMetadataDto, DynamicFieldMetadataDtoDict
from .enums.row_height import RowHeightOrStr
from .enums.timeline_layout import TimelineLayoutOrStr
from .enums.timeline_scale import TimelineScaleOrStr


class ViewMetadataDtoViewDto(SdkBaseModel):
    """View-specific metadata (column widths, date fields, etc.)"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Type of the view metadata (should match view type)"""

    show_thumbnail: Optional[bool] = Field(default=UNSET, alias="showThumbnail")
    """Whether to show thumbnail images in the view"""

    show_record_coloring: Optional[bool] = Field(default=UNSET, alias="showRecordColoring")
    """Whether to show record coloring in the view"""

    column_metadata: Optional[list[ColumnMetadata]] = Field(default=UNSET, alias="columnMetadata")
    """Column metadata for table views (visibility and width)"""

    new_column_metadata: Optional[list[ColumnMetadata]] = Field(default=UNSET, alias="newColumnMetadata")
    """New column metadata for table views (visible fields only)"""

    row_order: Optional[list[str]] = Field(default=UNSET, alias="rowOrder")
    """Custom row order for table views (deprecated)"""

    start_date_key: Optional[str] = Field(default=UNSET, alias="startDateKey")
    """Field ID of the start date field (required for timeline and calendar views)"""

    end_date_key: Optional[str] = Field(default=UNSET, alias="endDateKey")
    """Field ID of the end date field (for timeline and calendar views)"""

    timeline_scale: Optional[TimelineScaleOrStr] = Field(default=UNSET, alias="timelineScale")
    """Timeline scale type for timeline views"""

    card_field_ids: Optional[list[str]] = Field(default=UNSET, alias="cardFieldIds")
    """Field IDs to display on timeline bars or calendar cards"""

    coloring: Optional[ColoringViewMetadataDto] = UNSET
    """Coloring configuration for conditional formatting"""

    row_height: Optional[RowHeightOrStr] = Field(default=UNSET, alias="rowHeight")
    """Row height setting for table and calendar views"""

    truncate_record_content: Optional[bool] = Field(default=UNSET, alias="truncateRecordContent")
    """Whether to truncate record content in timeline views"""

    timeline_layout: Optional[TimelineLayoutOrStr] = Field(default=UNSET, alias="timelineLayout")
    """Layout for timeline views: 'stacked' or 'swimlane'"""

    dynamic_field_metadata: Optional[DynamicFieldMetadataDto] = Field(default=UNSET, alias="dynamicFieldMetadata")
    """Dynamic field metadata for global/dynamic record types"""


class ViewMetadataDtoViewDtoDict(TypedDict):
    type_: NotRequired[str]
    show_thumbnail: NotRequired[bool]
    show_record_coloring: NotRequired[bool]
    column_metadata: NotRequired[list[ColumnMetadataDict]]
    new_column_metadata: NotRequired[list[ColumnMetadataDict]]
    row_order: NotRequired[list[str]]
    start_date_key: NotRequired[str]
    end_date_key: NotRequired[str]
    timeline_scale: NotRequired[TimelineScaleOrStr]
    card_field_ids: NotRequired[list[str]]
    coloring: NotRequired[ColoringViewMetadataDtoDict]
    row_height: NotRequired[RowHeightOrStr]
    truncate_record_content: NotRequired[bool]
    timeline_layout: NotRequired[TimelineLayoutOrStr]
    dynamic_field_metadata: NotRequired[DynamicFieldMetadataDtoDict]
