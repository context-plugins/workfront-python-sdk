from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_problem_detail import V2ProblemDetail

GetRecordTypesByWorkspaceErrorBody: TypeAlias = V2ProblemDetail | RawError


@dataclass(frozen=True, slots=True)
class _GetRecordTypesByWorkspaceError:
    def map(self, status_code: int, content: bytes) -> GetRecordTypesByWorkspaceErrorBody:
        match status_code:
            case 401 | 403 | 404 | 500:
                return decode_json[V2ProblemDetail](content)
            case _:
                return RawError(status_code, content)


get_record_types_by_workspace_error_mapper: Final[
    ErrorMapper[GetRecordTypesByWorkspaceErrorBody]
] = _GetRecordTypesByWorkspaceError()
