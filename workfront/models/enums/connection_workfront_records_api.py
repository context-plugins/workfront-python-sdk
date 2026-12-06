from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionWorkfrontRecordsApi(str, Enum):
    WORKFRONT = "WORKFRONT"
    AEM = "AEM"

    __str__ = str.__str__


ConnectionWorkfrontRecordsApiOrStr: TypeAlias = Annotated[
    ConnectionWorkfrontRecordsApi | str, open_enum_validator(ConnectionWorkfrontRecordsApi)
]
