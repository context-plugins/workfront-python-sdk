from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BulkDeleteRequestDto(SdkBaseModel):
    """List of record IDs to delete"""

    ids: list[str]
    """List of record IDs to delete (max 100)"""


class BulkDeleteRequestDtoDict(TypedDict):
    ids: list[str]
