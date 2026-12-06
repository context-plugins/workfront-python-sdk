<!-- Generated file — do not edit; regenerated with the SDK. -->

# Views — operations

Accessor: `client.views` · Source: `workfront/apis/views.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.views.create_view

- **Route**: `POST /v2/record-types/{recordTypeId}/views`
- **Signature**: `def create_view(record_type_id: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`, `body`
- **Params**: `record_type_id` — path `recordTypeId` · `body` — JSON body
- **Returns (parsed)**: `ViewDto`
- **Returns (raw)**: `ApiResult[ViewDto, CreateViewErrorBody]`
- **Error**: `CreateViewErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewDto` | `workfront/models/view_dto.py` |
| `ViewDtoDict` | `workfront/models/view_dto.py` |
| `CreateViewErrorBody` | `workfront/errors/create_view_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.views.delete_view

- **Route**: `DELETE /v2/views/{id}`
- **Signature**: `def delete_view(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteViewErrorBody]`
- **Error**: `DeleteViewErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteViewErrorBody` | `workfront/errors/delete_view_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.views.get_view

- **Route**: `GET /v2/views/{id}`
- **Signature**: `def get_view(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ViewDto`
- **Returns (raw)**: `ApiResult[ViewDto, GetViewErrorBody]`
- **Error**: `GetViewErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewDto` | `workfront/models/view_dto.py` |
| `GetViewErrorBody` | `workfront/errors/get_view_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.views.get_views_by_record_type

- **Route**: `GET /v2/record-types/{recordTypeId}/views`
- **Signature**: `def get_views_by_record_type(record_type_id: str, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type_id`
- **Params**: `record_type_id` — path `recordTypeId` · `cursor` — query · `limit` — query
- **Returns (parsed)**: `CursorResponseViewDto`
- **Returns (raw)**: `ApiResult[CursorResponseViewDto, GetViewsByRecordTypeErrorBody]`
- **Error**: `GetViewsByRecordTypeErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CursorResponseViewDto` | `workfront/models/cursor_response_view_dto.py` |
| `GetViewsByRecordTypeErrorBody` | `workfront/errors/get_views_by_record_type_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.views.patch_view

- **Route**: `PATCH /v2/views/{id}`
- **Signature**: `def patch_view(id_: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ViewDto`
- **Returns (raw)**: `ApiResult[ViewDto, PatchViewErrorBody]`
- **Error**: `PatchViewErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewDto` | `workfront/models/view_dto.py` |
| `ViewDtoDict` | `workfront/models/view_dto.py` |
| `PatchViewErrorBody` | `workfront/errors/patch_view_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.views.update_view

- **Route**: `PUT /v2/views/{id}`
- **Signature**: `def update_view(id_: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ViewDto`
- **Returns (raw)**: `ApiResult[ViewDto, UpdateViewErrorBody]`
- **Error**: `UpdateViewErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewDto` | `workfront/models/view_dto.py` |
| `ViewDtoDict` | `workfront/models/view_dto.py` |
| `UpdateViewErrorBody` | `workfront/errors/update_view_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

