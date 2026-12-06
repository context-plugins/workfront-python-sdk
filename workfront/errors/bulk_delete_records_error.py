from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_problem_detail import V2ProblemDetail

BulkDeleteRecordsErrorBody: TypeAlias = V2ProblemDetail | RawError


@dataclass(frozen=True, slots=True)
class _BulkDeleteRecordsError:
    def map(self, status_code: int, content: bytes) -> BulkDeleteRecordsErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return decode_json[V2ProblemDetail](content)
            case _:
                return RawError(status_code, content)


bulk_delete_records_error_mapper: Final[ErrorMapper[BulkDeleteRecordsErrorBody]] = _BulkDeleteRecordsError()
