from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_problem_detail import V2ProblemDetail

CreateWorkspaceErrorBody: TypeAlias = V2ProblemDetail | RawError


@dataclass(frozen=True, slots=True)
class _CreateWorkspaceError:
    def map(self, status_code: int, content: bytes) -> CreateWorkspaceErrorBody:
        match status_code:
            case 400 | 401 | 403 | 500:
                return decode_json[V2ProblemDetail](content)
            case _:
                return RawError(status_code, content)


create_workspace_error_mapper: Final[ErrorMapper[CreateWorkspaceErrorBody]] = _CreateWorkspaceError()
