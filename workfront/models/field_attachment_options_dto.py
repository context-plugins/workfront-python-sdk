from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldAttachmentOptionsDto(SdkBaseModel):
    """Attachment field options"""

    show_thumbnail: Optional[bool] = Field(default=UNSET, alias="showThumbnail")
    """Whether to display attachment thumbnails"""

    show_title: Optional[bool] = Field(default=UNSET, alias="showTitle")
    """Whether to display attachment titles"""


class FieldAttachmentOptionsDtoDict(TypedDict):
    show_thumbnail: NotRequired[bool]
    show_title: NotRequired[bool]
