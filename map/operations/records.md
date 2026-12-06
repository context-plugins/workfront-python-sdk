<!-- Generated file — do not edit; regenerated with the SDK. -->

# Records — operations

Accessor: `client.records` · Source: `workfront/apis/records.py` · 22 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.records.bulk_create_records

- **Route**: `POST /v2/record-types/{recordTypeId}/records/bulk`
- **Signature**: `def bulk_create_records(record_type_id: str, body: list[RecordBaseDto | RecordBaseDtoDict], *, aliased: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`, `body`
- **Params**: `record_type_id` — path `recordTypeId` · `aliased` — query · `body` — JSON body
- **Returns (parsed)**: `RecordBulkResponseDto`
- **Returns (raw)**: `ApiResult[RecordBulkResponseDto, BulkCreateRecordsErrorBody]`
- **Error**: `BulkCreateRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordBaseDto` | `workfront/models/record_base_dto.py` |
| `RecordBaseDtoDict` | `workfront/models/record_base_dto.py` |
| `RecordBulkResponseDto` | `workfront/models/record_bulk_response_dto.py` |
| `BulkCreateRecordsErrorBody` | `workfront/errors/bulk_create_records_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.bulk_delete_records

- **Route**: `DELETE /v2/record-types/{recordTypeId}/records/bulk`
- **Signature**: `def bulk_delete_records(record_type_id: str, body: BulkDeleteRequestDto | BulkDeleteRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`, `body`
- **Params**: `record_type_id` — path `recordTypeId` · `body` — JSON body
- **Returns (parsed)**: `RecordBulkResponseDto`
- **Returns (raw)**: `ApiResult[RecordBulkResponseDto, BulkDeleteRecordsErrorBody]`
- **Error**: `BulkDeleteRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BulkDeleteRequestDto` | `workfront/models/bulk_delete_request_dto.py` |
| `BulkDeleteRequestDtoDict` | `workfront/models/bulk_delete_request_dto.py` |
| `RecordBulkResponseDto` | `workfront/models/record_bulk_response_dto.py` |
| `BulkDeleteRecordsErrorBody` | `workfront/errors/bulk_delete_records_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.bulk_patch_records

- **Route**: `PATCH /v2/record-types/{recordTypeId}/records/bulk`
- **Signature**: `def bulk_patch_records(record_type_id: str, body: list[RecordBaseDto | RecordBaseDtoDict], *, aliased: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`, `body`
- **Params**: `record_type_id` — path `recordTypeId` · `aliased` — query · `body` — JSON body
- **Returns (parsed)**: `RecordBulkResponseDto`
- **Returns (raw)**: `ApiResult[RecordBulkResponseDto, BulkPatchRecordsErrorBody]`
- **Error**: `BulkPatchRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordBaseDto` | `workfront/models/record_base_dto.py` |
| `RecordBaseDtoDict` | `workfront/models/record_base_dto.py` |
| `RecordBulkResponseDto` | `workfront/models/record_bulk_response_dto.py` |
| `BulkPatchRecordsErrorBody` | `workfront/errors/bulk_patch_records_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.bulk_update_records

- **Route**: `PUT /v2/record-types/{recordTypeId}/records/bulk`
- **Signature**: `def bulk_update_records(record_type_id: str, body: list[RecordBaseDto | RecordBaseDtoDict], *, aliased: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`, `body`
- **Params**: `record_type_id` — path `recordTypeId` · `aliased` — query · `body` — JSON body
- **Returns (parsed)**: `RecordBulkResponseDto`
- **Returns (raw)**: `ApiResult[RecordBulkResponseDto, BulkUpdateRecordsErrorBody]`
- **Error**: `BulkUpdateRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordBaseDto` | `workfront/models/record_base_dto.py` |
| `RecordBaseDtoDict` | `workfront/models/record_base_dto.py` |
| `RecordBulkResponseDto` | `workfront/models/record_bulk_response_dto.py` |
| `BulkUpdateRecordsErrorBody` | `workfront/errors/bulk_update_records_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.create_record

- **Route**: `POST /v1/records`
- **Signature**: `def create_record(body: RecordDto | RecordDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RecordDto`
- **Returns (raw)**: `ApiResult[RecordDto, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `RecordDto` | `workfront/models/record_dto.py` |
| `RecordDtoDict` | `workfront/models/record_dto.py` |

### client.records.delete_record

- **Route**: `DELETE /v1/records/{id}`
- **Signature**: `def delete_record(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.records.delete_thumbnail

- **Route**: `DELETE /v2/records/{id}/thumbnail`
- **Signature**: `def delete_thumbnail(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteThumbnailErrorBody]`
- **Error**: `DeleteThumbnailErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteThumbnailErrorBody` | `workfront/errors/delete_thumbnail_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.delete_v2_records_by_id

- **Route**: `DELETE /v2/records/{id}`
- **Signature**: `def delete_v2_records_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteV2RecordsByIdErrorBody]`
- **Error**: `DeleteV2RecordsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteV2RecordsByIdErrorBody` | `workfront/errors/delete_v2_records_by_id_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.get_history

- **Route**: `GET /v2/records/{id}/history`
- **Signature**: `def get_history(id_: str, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `cursor` — query · `limit` — query
- **Returns (parsed)**: `CursorResponseHistoryEntryDto`
- **Returns (raw)**: `ApiResult[CursorResponseHistoryEntryDto, GetHistoryErrorBody]`
- **Error**: `GetHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CursorResponseHistoryEntryDto` | `workfront/models/cursor_response_history_entry_dto.py` |
| `GetHistoryErrorBody` | `workfront/errors/get_history_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.get_record

- **Route**: `GET /v1/records/{id}`
- **Signature**: `def get_record(id_: str, *, aliased: bool | None = None, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `aliased` — query · `attributes` — query
- **Returns (parsed)**: `RecordDto`
- **Returns (raw)**: `ApiResult[RecordDto, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `RecordDto` | `workfront/models/record_dto.py` |

### client.records.get_records_by_record_type

- **Route**: `GET /v2/record-types/{recordTypeId}/records`
- **Signature**: `def get_records_by_record_type(record_type_id: str, *, page: int | None = 0, size: int | None = 20, sort: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`
- **Params**: `record_type_id` — path `recordTypeId` · `page` — query · `size` — query · `sort` — query
- **Returns (parsed)**: `PageRecordDto`
- **Returns (raw)**: `ApiResult[PageRecordDto, GetRecordsByRecordTypeErrorBody]`
- **Error**: `GetRecordsByRecordTypeErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PageRecordDto` | `workfront/models/page_record_dto.py` |
| `GetRecordsByRecordTypeErrorBody` | `workfront/errors/get_records_by_record_type_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.get_v2_record_types_by_record_type_id_records_search

- **Route**: `GET /v2/record-types/{recordTypeId}/records/search`
- **Signature**: `def get_v2_record_types_by_record_type_id_records_search(record_type_id: str, *, record_type_alias: str | None = None, aliased: bool | None = False, filter_: str | None = None, grouping_field_ids: list[str] | None = None, scope_workspace_ids: list[str] | None = None, global_record_type_workspace_field_id: str | None = None, field_ids: list[str] | None = None, field_aliases: list[str] | None = None, page: int | None = 0, size: int | None = 100, sort: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`
- **Params**: `record_type_id` — path `recordTypeId` · `record_type_alias` — query `recordTypeAlias` · `aliased` — query · `filter_` — query `filter` · `grouping_field_ids` — query `groupingFieldIds` · `scope_workspace_ids` — query `scopeWorkspaceIds` · `global_record_type_workspace_field_id` — query `globalRecordTypeWorkspaceFieldId` · `field_ids` — query `fieldIds` · `field_aliases` — query `fieldAliases` · `page` — query · `size` — query · `sort` — query
- **Returns (parsed)**: `RecordSearchPageDto`
- **Returns (raw)**: `ApiResult[RecordSearchPageDto, GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody]`
- **Error**: `GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordSearchPageDto` | `workfront/models/record_search_page_dto.py` |
| `GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody` | `workfront/errors/get_v2_record_types_by_record_type_id_records_search_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.get_v2_records_by_id

- **Route**: `GET /v2/records/{id}`
- **Signature**: `def get_v2_records_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `RecordDto2`
- **Returns (raw)**: `ApiResult[RecordDto2, GetV2RecordsByIdErrorBody]`
- **Error**: `GetV2RecordsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordDto2` | `workfront/models/record_dto2.py` |
| `GetV2RecordsByIdErrorBody` | `workfront/errors/get_v2_records_by_id_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.move_records

- **Route**: `POST /v2/record-types/{recordTypeId}/records/move`
- **Signature**: `def move_records(record_type_id: str, body: MoveRecordsRequestDto | MoveRecordsRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`, `body`
- **Params**: `record_type_id` — path `recordTypeId` · `body` — JSON body
- **Returns (parsed)**: `RecordBulkResponseDto`
- **Returns (raw)**: `ApiResult[RecordBulkResponseDto, MoveRecordsErrorBody]`
- **Error**: `MoveRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MoveRecordsRequestDto` | `workfront/models/move_records_request_dto.py` |
| `MoveRecordsRequestDtoDict` | `workfront/models/move_records_request_dto.py` |
| `RecordBulkResponseDto` | `workfront/models/record_bulk_response_dto.py` |
| `MoveRecordsErrorBody` | `workfront/errors/move_records_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.patch_record

- **Route**: `PATCH /v2/records/{id}`
- **Signature**: `def patch_record(id_: str, body: RecordBaseDto | RecordBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `RecordDto2`
- **Returns (raw)**: `ApiResult[RecordDto2, PatchRecordErrorBody]`
- **Error**: `PatchRecordErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordBaseDto` | `workfront/models/record_base_dto.py` |
| `RecordBaseDtoDict` | `workfront/models/record_base_dto.py` |
| `RecordDto2` | `workfront/models/record_dto2.py` |
| `PatchRecordErrorBody` | `workfront/errors/patch_record_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.post_v2_record_types_by_record_type_id_records

- **Route**: `POST /v2/record-types/{recordTypeId}/records`
- **Signature**: `def post_v2_record_types_by_record_type_id_records(record_type_id: str, body: RecordBaseDto | RecordBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`, `body`
- **Params**: `record_type_id` — path `recordTypeId` · `body` — JSON body
- **Returns (parsed)**: `RecordDto2`
- **Returns (raw)**: `ApiResult[RecordDto2, PostV2RecordTypesByRecordTypeIdRecordsErrorBody]`
- **Error**: `PostV2RecordTypesByRecordTypeIdRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordBaseDto` | `workfront/models/record_base_dto.py` |
| `RecordBaseDtoDict` | `workfront/models/record_base_dto.py` |
| `RecordDto2` | `workfront/models/record_dto2.py` |
| `PostV2RecordTypesByRecordTypeIdRecordsErrorBody` | `workfront/errors/post_v2_record_types_by_record_type_id_records_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.post_v2_record_types_by_record_type_id_records_search

- **Route**: `POST /v2/record-types/{recordTypeId}/records/search`
- **Signature**: `def post_v2_record_types_by_record_type_id_records_search(record_type_id: str, body: RecordSearchRequestDto | RecordSearchRequestDtoDict, *, aliased: bool | None = False, field_ids: list[str] | None = None, field_aliases: list[str] | None = None, page: int | None = 0, size: int | None = 100, sort: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`, `body`
- **Params**: `record_type_id` — path `recordTypeId` · `aliased` — query · `field_ids` — query `fieldIds` · `field_aliases` — query `fieldAliases` · `page` — query · `size` — query · `sort` — query · `body` — JSON body
- **Returns (parsed)**: `RecordSearchPageDto`
- **Returns (raw)**: `ApiResult[RecordSearchPageDto, PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody]`
- **Error**: `PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordSearchRequestDto` | `workfront/models/record_search_request_dto.py` |
| `RecordSearchRequestDtoDict` | `workfront/models/record_search_request_dto.py` |
| `RecordSearchPageDto` | `workfront/models/record_search_page_dto.py` |
| `PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody` | `workfront/errors/post_v2_record_types_by_record_type_id_records_search_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.put_v2_records_by_id

- **Route**: `PUT /v2/records/{id}`
- **Signature**: `def put_v2_records_by_id(id_: str, body: RecordBaseDto | RecordBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `RecordDto2`
- **Returns (raw)**: `ApiResult[RecordDto2, PutV2RecordsByIdErrorBody]`
- **Error**: `PutV2RecordsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 422, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordBaseDto` | `workfront/models/record_base_dto.py` |
| `RecordBaseDtoDict` | `workfront/models/record_base_dto.py` |
| `RecordDto2` | `workfront/models/record_dto2.py` |
| `PutV2RecordsByIdErrorBody` | `workfront/errors/put_v2_records_by_id_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.records.search_records_get

- **Route**: `GET /v1/records/search`
- **Signature**: `def search_records_get(*, record_type_id: str | None = None, record_type_alias: str | None = None, aliased: bool | None = None, filters: str | None = None, grouping_field_ids: list[str] | None = None, offset: int | None = 0, limit: int | None = 500, row_order_view_id: str | None = None, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `record_type_id` — query `recordTypeId` · `record_type_alias` — query `recordTypeAlias` · `aliased` — query · `filters` — query · `grouping_field_ids` — query `groupingFieldIds` · `offset` — query · `limit` — query · `row_order_view_id` — query `rowOrderViewId` · `attributes` — query
- **Returns (parsed)**: `GroupedRecordsDto`
- **Returns (raw)**: `ApiResult[GroupedRecordsDto, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `GroupedRecordsDto` | `workfront/models/grouped_records_dto.py` |

### client.records.search_records_post

- **Route**: `POST /v1/records/search`
- **Signature**: `def search_records_post(body: RecordSearchDto | RecordSearchDtoDict, *, record_type_alias: str | None = None, aliased: bool | None = None, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `record_type_alias` — query `recordTypeAlias` · `aliased` — query · `attributes` — query · `body` — JSON body
- **Returns (parsed)**: `GroupedRecordsDto`
- **Returns (raw)**: `ApiResult[GroupedRecordsDto, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `RecordSearchDto` | `workfront/models/record_search_dto.py` |
| `RecordSearchDtoDict` | `workfront/models/record_search_dto.py` |
| `GroupedRecordsDto` | `workfront/models/grouped_records_dto.py` |

### client.records.update_record

- **Route**: `PUT /v1/records/{id}`
- **Signature**: `def update_record(id_: str, body: RecordDto | RecordDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `RecordDto`
- **Returns (raw)**: `ApiResult[RecordDto, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `RecordDto` | `workfront/models/record_dto.py` |
| `RecordDtoDict` | `workfront/models/record_dto.py` |

### client.records.upload_thumbnail

- **Route**: `POST /v2/records/{id}/thumbnail`
- **Signature**: `def upload_thumbnail(id_: str, file: FileInput, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `file`
- **Params**: `id_` — path `id` · `file` — multipart file
- **Returns (parsed)**: `RecordDto2`
- **Returns (raw)**: `ApiResult[RecordDto2, UploadThumbnailErrorBody]`
- **Error**: `UploadThumbnailErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 413, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordDto2` | `workfront/models/record_dto2.py` |
| `UploadThumbnailErrorBody` | `workfront/errors/upload_thumbnail_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

