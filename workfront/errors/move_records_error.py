from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_problem_detail import V2ProblemDetail

MoveRecordsErrorBody: TypeAlias = V2ProblemDetail | RawError


@dataclass(frozen=True, slots=True)
class _MoveRecordsError:
    def map(self, status_code: int, content: bytes) -> MoveRecordsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return decode_json[V2ProblemDetail](content)
            case _:
                return RawError(status_code, content)


move_records_error_mapper: Final[ErrorMapper[MoveRecordsErrorBody]] = _MoveRecordsError()
