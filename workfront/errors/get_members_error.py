from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_problem_detail import V2ProblemDetail

GetMembersErrorBody: TypeAlias = V2ProblemDetail | RawError


@dataclass(frozen=True, slots=True)
class _GetMembersError:
    def map(self, status_code: int, content: bytes) -> GetMembersErrorBody:
        match status_code:
            case 400 | 401 | 403 | 500:
                return decode_json[V2ProblemDetail](content)
            case _:
                return RawError(status_code, content)


get_members_error_mapper: Final[ErrorMapper[GetMembersErrorBody]] = _GetMembersError()
