from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode import ModeOrStr
from .permission_subject_dto import PermissionSubjectDto, PermissionSubjectDtoDict


class RecordTypePermissionSettingsDtoVariantZnhpzr(SdkBaseModel):
    """Default record-level permission rule for this record type. On read, the resolved rule for the current workspace
    context (defaulted to OPEN when never configured); omitted when the default-record-permissions feature is disabled.
    On PATCH/PUT, set this to configure the rule — for global record types it applies to the workspace given by the
    scopeWorkspaceId query param (defaulting to the primary workspace)."""

    mode: ModeOrStr
    """OPEN (all workspace contributors can edit new records) or RESTRICTED (only the creator + selected subjects can
    edit; inheritance of edit access disabled)"""

    subjects: Optional[list[PermissionSubjectDto]] = UNSET
    """Subjects with explicit edit access in RESTRICTED mode. Retained across mode toggles so a prior selection is
    restored when switching back to RESTRICTED."""


class RecordTypePermissionSettingsDtoVariantZnhpzrDict(TypedDict):
    mode: ModeOrStr
    subjects: NotRequired[list[PermissionSubjectDtoDict]]
