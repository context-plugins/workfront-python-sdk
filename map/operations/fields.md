<!-- Generated file — do not edit; regenerated with the SDK. -->

# Fields — operations

Accessor: `client.fields` · Source: `workfront/apis/fields.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fields.create_field

- **Route**: `POST /v2/record-types/{recordTypeId}/fields`
- **Signature**: `def create_field(record_type_id: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`, `body`
- **Params**: `record_type_id` — path `recordTypeId` · `body` — JSON body
- **Returns (parsed)**: `FieldDto`
- **Returns (raw)**: `ApiResult[FieldDto, CreateFieldErrorBody]`
- **Error**: `CreateFieldErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldDto` | `workfront/models/field_dto.py` |
| `FieldDtoDict` | `workfront/models/field_dto.py` |
| `CreateFieldErrorBody` | `workfront/errors/create_field_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.fields.delete_field

- **Route**: `DELETE /v2/fields/{id}`
- **Signature**: `def delete_field(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFieldErrorBody]`
- **Error**: `DeleteFieldErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFieldErrorBody` | `workfront/errors/delete_field_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.fields.get_field

- **Route**: `GET /v2/fields/{id}`
- **Signature**: `def get_field(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `FieldDto`
- **Returns (raw)**: `ApiResult[FieldDto, GetFieldErrorBody]`
- **Error**: `GetFieldErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldDto` | `workfront/models/field_dto.py` |
| `GetFieldErrorBody` | `workfront/errors/get_field_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.fields.get_fields_by_record_type

- **Route**: `GET /v2/record-types/{recordTypeId}/fields`
- **Signature**: `def get_fields_by_record_type(record_type_id: str, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`
- **Params**: `record_type_id` — path `recordTypeId` · `cursor` — query · `limit` — query
- **Returns (parsed)**: `CursorResponseFieldDto`
- **Returns (raw)**: `ApiResult[CursorResponseFieldDto, GetFieldsByRecordTypeErrorBody]`
- **Error**: `GetFieldsByRecordTypeErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CursorResponseFieldDto` | `workfront/models/cursor_response_field_dto.py` |
| `GetFieldsByRecordTypeErrorBody` | `workfront/errors/get_fields_by_record_type_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.fields.patch_field

- **Route**: `PATCH /v2/fields/{id}`
- **Signature**: `def patch_field(id_: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FieldDto`
- **Returns (raw)**: `ApiResult[FieldDto, PatchFieldErrorBody]`
- **Error**: `PatchFieldErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldDto` | `workfront/models/field_dto.py` |
| `FieldDtoDict` | `workfront/models/field_dto.py` |
| `PatchFieldErrorBody` | `workfront/errors/patch_field_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.fields.update_field

- **Route**: `PUT /v2/fields/{id}`
- **Signature**: `def update_field(id_: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `FieldDto`
- **Returns (raw)**: `ApiResult[FieldDto, UpdateFieldErrorBody]`
- **Error**: `UpdateFieldErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldDto` | `workfront/models/field_dto.py` |
| `FieldDtoDict` | `workfront/models/field_dto.py` |
| `UpdateFieldErrorBody` | `workfront/errors/update_field_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

