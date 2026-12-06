from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldUserOptionsDto(SdkBaseModel):
    """User field options"""

    multiple_users_allowed: Optional[bool] = Field(default=UNSET, alias="multipleUsersAllowed")
    """Whether multiple users can be selected"""


class FieldUserOptionsDtoDict(TypedDict):
    multiple_users_allowed: NotRequired[bool]
