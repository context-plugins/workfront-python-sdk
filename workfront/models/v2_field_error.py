from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V2FieldError(SdkBaseModel):
    """Field-level error detail used in validation errors and per-item batch failures."""

    field: Optional[str] = UNSET
    """Name of the field or path that caused the error."""

    message: Optional[str] = UNSET
    """Human-readable explanation of the error for this field."""

    code: Optional[str] = UNSET
    """Machine-readable code identifying the validation rule that failed."""


class V2FieldErrorDict(TypedDict):
    field: NotRequired[str]
    message: NotRequired[str]
    code: NotRequired[str]
