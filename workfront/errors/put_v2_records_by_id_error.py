from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_problem_detail import V2ProblemDetail

PutV2RecordsByIdErrorBody: TypeAlias = V2ProblemDetail | RawError


@dataclass(frozen=True, slots=True)
class _PutV2RecordsByIdError:
    def map(self, status_code: int, content: bytes) -> PutV2RecordsByIdErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 409 | 422 | 500:
                return decode_json[V2ProblemDetail](content)
            case _:
                return RawError(status_code, content)


put_v2_records_by_id_error_mapper: Final[ErrorMapper[PutV2RecordsByIdErrorBody]] = _PutV2RecordsByIdError()
