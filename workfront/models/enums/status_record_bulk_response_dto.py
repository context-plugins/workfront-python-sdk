from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRecordBulkResponseDto(str, Enum):
    """Overall bulk operation status."""

    SUCCESS = "success"
    PARTIAL = "partial"
    FAILED = "failed"

    __str__ = str.__str__


StatusRecordBulkResponseDtoOrStr: TypeAlias = Annotated[
    StatusRecordBulkResponseDto | str, open_enum_validator(StatusRecordBulkResponseDto)
]
