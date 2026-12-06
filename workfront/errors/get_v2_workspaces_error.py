from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_problem_detail import V2ProblemDetail

GetV2WorkspacesErrorBody: TypeAlias = V2ProblemDetail | RawError


@dataclass(frozen=True, slots=True)
class _GetV2WorkspacesError:
    def map(self, status_code: int, content: bytes) -> GetV2WorkspacesErrorBody:
        match status_code:
            case 401 | 403 | 500:
                return decode_json[V2ProblemDetail](content)
            case _:
                return RawError(status_code, content)


get_v2_workspaces_error_mapper: Final[ErrorMapper[GetV2WorkspacesErrorBody]] = _GetV2WorkspacesError()
