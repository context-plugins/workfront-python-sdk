from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_problem_detail import V2ProblemDetail

GetViewsByRecordTypeErrorBody: TypeAlias = V2ProblemDetail | RawError


@dataclass(frozen=True, slots=True)
class _GetViewsByRecordTypeError:
    def map(self, status_code: int, content: bytes) -> GetViewsByRecordTypeErrorBody:
        match status_code:
            case 401 | 403 | 404 | 500:
                return decode_json[V2ProblemDetail](content)
            case _:
                return RawError(status_code, content)


get_views_by_record_type_error_mapper: Final[ErrorMapper[GetViewsByRecordTypeErrorBody]] = _GetViewsByRecordTypeError()
