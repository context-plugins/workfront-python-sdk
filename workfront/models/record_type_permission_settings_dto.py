from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode import ModeOrStr
from .permission_subject_dto import PermissionSubjectDto, PermissionSubjectDtoDict


class RecordTypePermissionSettingsDto(SdkBaseModel):
    """Default record-level permission rule for a record type"""

    mode: ModeOrStr
    """OPEN (all workspace contributors can edit new records) or RESTRICTED (only the creator + selected subjects can
    edit; inheritance of edit access disabled)"""

    subjects: Optional[list[PermissionSubjectDto]] = UNSET
    """Subjects with explicit edit access in RESTRICTED mode. Retained across mode toggles so a prior selection is
    restored when switching back to RESTRICTED."""


class RecordTypePermissionSettingsDtoDict(TypedDict):
    mode: ModeOrStr
    subjects: NotRequired[list[PermissionSubjectDtoDict]]
