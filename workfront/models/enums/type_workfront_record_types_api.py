from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeWorkfrontRecordTypesApi(str, Enum):
    """Type of the authorization subject"""

    MAESTRO_WORKSPACE = "maestro/workspace"
    MAESTRO_PUBLIC_WORKSPACE = "maestro/public_workspace"
    MAESTRO_RECORDTYPE = "maestro/recordtype"
    MAESTRO_RECORD = "maestro/record"
    REDROCK_USER = "redrock/user"
    REDROCK_GROUP = "redrock/group"
    REDROCK_CMPY = "redrock/cmpy"
    REDROCK_CUST = "redrock/cust"
    REDROCK_TEAMOB = "redrock/teamob"
    REDROCK_ROLE = "redrock/role"
    IMS_USER = "ims/user"
    MEMBER = "member"
    GROUPMEMBER = "groupmember"
    MAESTRO_VIEW = "maestro/view"
    MAESTRO_DYNAMIC_RECORDTYPE = "maestro/dynamic_recordtype"
    MAESTRO_FIELD = "maestro/field"

    __str__ = str.__str__


TypeWorkfrontRecordTypesApiOrStr: TypeAlias = Annotated[
    TypeWorkfrontRecordTypesApi | str, open_enum_validator(TypeWorkfrontRecordTypesApi)
]
