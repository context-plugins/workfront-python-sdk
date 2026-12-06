from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.v2_problem_detail import V2ProblemDetail

GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody: TypeAlias = V2ProblemDetail | RawError


@dataclass(frozen=True, slots=True)
class _GetV2RecordTypesByRecordTypeIdRecordsSearchError:
    def map(self, status_code: int, content: bytes) -> GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404 | 500:
                return decode_json[V2ProblemDetail](content)
            case _:
                return RawError(status_code, content)


get_v2_record_types_by_record_type_id_records_search_error_mapper: Final[
    ErrorMapper[GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody]
] = _GetV2RecordTypesByRecordTypeIdRecordsSearchError()
