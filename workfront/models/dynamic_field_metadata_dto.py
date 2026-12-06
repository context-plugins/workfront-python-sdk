from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DynamicFieldMetadataDto(SdkBaseModel):
    """Dynamic field metadata for global/dynamic record types"""

    scope_workspace_id: Optional[str] = Field(default=UNSET, alias="scopeWorkspaceId")
    """Workspace ID this view is scoped to"""

    dynamic_field_ids: Optional[list[str]] = Field(default=UNSET, alias="dynamicFieldIds")
    """Field IDs that are workspace-specific (dynamic) in this view"""


class DynamicFieldMetadataDtoDict(TypedDict):
    scope_workspace_id: NotRequired[str]
    dynamic_field_ids: NotRequired[list[str]]
