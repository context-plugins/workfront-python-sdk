from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldFormulaOptionsDtoWorkfrontRecordTypesApi(SdkBaseModel):
    formula: Optional[str] = UNSET


class FieldFormulaOptionsDtoWorkfrontRecordTypesApiDict(TypedDict):
    formula: NotRequired[str]
