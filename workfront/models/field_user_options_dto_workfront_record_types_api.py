from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldUserOptionsDtoWorkfrontRecordTypesApi(SdkBaseModel):
    multiple_users_allowed: Optional[bool] = Field(default=UNSET, alias="multipleUsersAllowed")


class FieldUserOptionsDtoWorkfrontRecordTypesApiDict(TypedDict):
    multiple_users_allowed: NotRequired[bool]
