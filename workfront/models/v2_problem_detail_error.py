from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .v2_field_error import V2FieldError, V2FieldErrorDict


class V2ProblemDetailError(SdkBaseModel):
    """RFC 7807 Problem Details error response for V2 endpoints."""

    title: str
    """Short, human-readable summary of the error type. Same for all occurrences of the same error."""

    status: int
    """HTTP status code of the response."""

    detail: str
    """Human-readable, resource-specific explanation of this error occurrence. Always English."""

    error_code: str = Field(alias="errorCode")
    """Machine-readable error code (enum name)."""

    message_arguments: Optional[dict[str, str]] = Field(default=UNSET, alias="messageArguments")
    """Named parameters used to compose the detail message. Values are always strings."""

    request_id: str = Field(alias="requestId")
    """Request correlation ID for tracing and support."""

    errors: Optional[list[V2FieldError]] = UNSET
    """Field-level or per-item error details. Present for validation, business-rule, or batch failures."""


class V2ProblemDetailErrorDict(TypedDict):
    title: str
    status: int
    detail: str
    error_code: str
    message_arguments: NotRequired[dict[str, str]]
    request_id: str
    errors: NotRequired[list[V2FieldErrorDict]]
