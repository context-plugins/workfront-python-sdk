<!-- Generated file — do not edit; regenerated with the SDK. -->

# RecordTypes — operations

Accessor: `client.record_types` · Source: `workfront/apis/record_types.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.record_types.create_record_type

- **Route**: `POST /v2/workspaces/{workspaceId}/record-types`
- **Signature**: `def create_record_type(workspace_id: str, body: RecordTypeBaseDto | RecordTypeBaseDtoDict, *, section_index: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `body`
- **Params**: `workspace_id` — path `workspaceId` · `section_index` — query `sectionIndex` · `body` — JSON body
- **Returns (parsed)**: `RecordTypeDto2`
- **Returns (raw)**: `ApiResult[RecordTypeDto2, CreateRecordTypeErrorBody]`
- **Error**: `CreateRecordTypeErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordTypeBaseDto` | `workfront/models/record_type_base_dto.py` |
| `RecordTypeBaseDtoDict` | `workfront/models/record_type_base_dto.py` |
| `RecordTypeDto2` | `workfront/models/record_type_dto2.py` |
| `CreateRecordTypeErrorBody` | `workfront/errors/create_record_type_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.record_types.delete_record_type

- **Route**: `DELETE /v2/record-types/{id}`
- **Signature**: `def delete_record_type(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRecordTypeErrorBody]`
- **Error**: `DeleteRecordTypeErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRecordTypeErrorBody` | `workfront/errors/delete_record_type_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.record_types.detach_record_type_from_workspace

- **Route**: `POST /v2/workspaces/{workspaceId}/record-types/{recordTypeId}/detach`
- **Signature**: `def detach_record_type_from_workspace(workspace_id: str, record_type_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`, `record_type_id`
- **Params**: `workspace_id` — path `workspaceId` · `record_type_id` — path `recordTypeId`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachRecordTypeFromWorkspaceErrorBody]`
- **Error**: `DetachRecordTypeFromWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetachRecordTypeFromWorkspaceErrorBody` | `workfront/errors/detach_record_type_from_workspace_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.record_types.get_global_record_types

- **Route**: `GET /v2/workspaces/{workspaceId}/global-record-types`
- **Signature**: `def get_global_record_types(workspace_id: str, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId` · `cursor` — query · `limit` — query
- **Returns (parsed)**: `CursorResponseRecordTypeDto`
- **Returns (raw)**: `ApiResult[CursorResponseRecordTypeDto, GetGlobalRecordTypesErrorBody]`
- **Error**: `GetGlobalRecordTypesErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CursorResponseRecordTypeDto` | `workfront/models/cursor_response_record_type_dto.py` |
| `GetGlobalRecordTypesErrorBody` | `workfront/errors/get_global_record_types_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.record_types.get_record_type

- **Route**: `GET /v1/record-types/{id}`
- **Signature**: `def get_record_type(id_: str, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `attributes` — query
- **Returns (parsed)**: `RecordTypeDto`
- **Returns (raw)**: `ApiResult[RecordTypeDto, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `RecordTypeDto` | `workfront/models/record_type_dto.py` |

### client.record_types.get_record_types

- **Route**: `GET /v1/record-types`
- **Signature**: `def get_record_types(workspace_id: str, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — query `workspaceId` · `attributes` — query
- **Returns (parsed)**: `list[RecordTypeDto]`
- **Returns (raw)**: `ApiResult[list[RecordTypeDto], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `RecordTypeDto` | `workfront/models/record_type_dto.py` |

### client.record_types.get_record_types_by_workspace

- **Route**: `GET /v2/workspaces/{workspaceId}/record-types`
- **Signature**: `def get_record_types_by_workspace(workspace_id: str, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workspace_id`
- **Params**: `workspace_id` — path `workspaceId` · `cursor` — query · `limit` — query
- **Returns (parsed)**: `CursorResponseRecordTypeDto`
- **Returns (raw)**: `ApiResult[CursorResponseRecordTypeDto, GetRecordTypesByWorkspaceErrorBody]`
- **Error**: `GetRecordTypesByWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CursorResponseRecordTypeDto` | `workfront/models/cursor_response_record_type_dto.py` |
| `GetRecordTypesByWorkspaceErrorBody` | `workfront/errors/get_record_types_by_workspace_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.record_types.get_v2_record_types_by_id

- **Route**: `GET /v2/record-types/{id}`
- **Signature**: `def get_v2_record_types_by_id(id_: str, *, scope_workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `scope_workspace_id` — query `scopeWorkspaceId`
- **Returns (parsed)**: `RecordTypeDto2`
- **Returns (raw)**: `ApiResult[RecordTypeDto2, GetV2RecordTypesByIdErrorBody]`
- **Error**: `GetV2RecordTypesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordTypeDto2` | `workfront/models/record_type_dto2.py` |
| `GetV2RecordTypesByIdErrorBody` | `workfront/errors/get_v2_record_types_by_id_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.record_types.patch_record_type

- **Route**: `PATCH /v2/record-types/{id}`
- **Signature**: `def patch_record_type(id_: str, body: RecordTypeDto2 | RecordTypeDto2Dict, *, scope_workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `scope_workspace_id` — query `scopeWorkspaceId` · `body` — JSON body
- **Returns (parsed)**: `RecordTypeDto2`
- **Returns (raw)**: `ApiResult[RecordTypeDto2, PatchRecordTypeErrorBody]`
- **Error**: `PatchRecordTypeErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordTypeDto2` | `workfront/models/record_type_dto2.py` |
| `RecordTypeDto2Dict` | `workfront/models/record_type_dto2.py` |
| `PatchRecordTypeErrorBody` | `workfront/errors/patch_record_type_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.record_types.update_record_type

- **Route**: `PUT /v2/record-types/{id}`
- **Signature**: `def update_record_type(id_: str, body: RecordTypeDto2 | RecordTypeDto2Dict, *, scope_workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `scope_workspace_id` — query `scopeWorkspaceId` · `body` — JSON body
- **Returns (parsed)**: `RecordTypeDto2`
- **Returns (raw)**: `ApiResult[RecordTypeDto2, UpdateRecordTypeErrorBody]`
- **Error**: `UpdateRecordTypeErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecordTypeDto2` | `workfront/models/record_type_dto2.py` |
| `RecordTypeDto2Dict` | `workfront/models/record_type_dto2.py` |
| `UpdateRecordTypeErrorBody` | `workfront/errors/update_record_type_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

