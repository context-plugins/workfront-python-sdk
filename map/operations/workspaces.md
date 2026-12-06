<!-- Generated file — do not edit; regenerated with the SDK. -->

# Workspaces — operations

Accessor: `client.workspaces` · Source: `workfront/apis/workspaces.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workspaces.create_workspace

- **Route**: `POST /v2/workspaces`
- **Signature**: `def create_workspace(body: WorkspaceBaseDto | WorkspaceBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `WorkspaceBaseDto`
- **Returns (raw)**: `ApiResult[WorkspaceBaseDto, CreateWorkspaceErrorBody]`
- **Error**: `CreateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspaceBaseDto` | `workfront/models/workspace_base_dto.py` |
| `WorkspaceBaseDtoDict` | `workfront/models/workspace_base_dto.py` |
| `CreateWorkspaceErrorBody` | `workfront/errors/create_workspace_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.workspaces.delete_workspace

- **Route**: `DELETE /v2/workspaces/{id}`
- **Signature**: `def delete_workspace(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteWorkspaceErrorBody]`
- **Error**: `DeleteWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWorkspaceErrorBody` | `workfront/errors/delete_workspace_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.workspaces.get_v2_workspaces

- **Route**: `GET /v2/workspaces`
- **Signature**: `def get_v2_workspaces(*, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `cursor` — query · `limit` — query
- **Returns (parsed)**: `CursorResponseWorkspaceDto`
- **Returns (raw)**: `ApiResult[CursorResponseWorkspaceDto, GetV2WorkspacesErrorBody]`
- **Error**: `GetV2WorkspacesErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CursorResponseWorkspaceDto` | `workfront/models/cursor_response_workspace_dto.py` |
| `GetV2WorkspacesErrorBody` | `workfront/errors/get_v2_workspaces_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.workspaces.get_v2_workspaces_by_id

- **Route**: `GET /v2/workspaces/{id}`
- **Signature**: `def get_v2_workspaces_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `WorkspaceBaseDto`
- **Returns (raw)**: `ApiResult[WorkspaceBaseDto, GetV2WorkspacesByIdErrorBody]`
- **Error**: `GetV2WorkspacesByIdErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [401, 403, 404, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspaceBaseDto` | `workfront/models/workspace_base_dto.py` |
| `GetV2WorkspacesByIdErrorBody` | `workfront/errors/get_v2_workspaces_by_id_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.workspaces.get_workspace

- **Route**: `GET /v1/workspaces/{id}`
- **Signature**: `def get_workspace(id_: str, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `attributes` — query
- **Returns (parsed)**: `WorkspaceDto`
- **Returns (raw)**: `ApiResult[WorkspaceDto, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `WorkspaceDto` | `workfront/models/workspace_dto.py` |

### client.workspaces.get_workspaces

- **Route**: `GET /v1/workspaces`
- **Signature**: `def get_workspaces(*, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `attributes` — query
- **Returns (parsed)**: `WorkspaceListDto`
- **Returns (raw)**: `ApiResult[WorkspaceListDto, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `WorkspaceListDto` | `workfront/models/workspace_list_dto.py` |

### client.workspaces.patch_workspace

- **Route**: `PATCH /v2/workspaces/{id}`
- **Signature**: `def patch_workspace(id_: str, body: WorkspaceBaseDto | WorkspaceBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `WorkspaceBaseDto`
- **Returns (raw)**: `ApiResult[WorkspaceBaseDto, PatchWorkspaceErrorBody]`
- **Error**: `PatchWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspaceBaseDto` | `workfront/models/workspace_base_dto.py` |
| `WorkspaceBaseDtoDict` | `workfront/models/workspace_base_dto.py` |
| `PatchWorkspaceErrorBody` | `workfront/errors/patch_workspace_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.workspaces.update_workspace

- **Route**: `PUT /v2/workspaces/{id}`
- **Signature**: `def update_workspace(id_: str, body: WorkspaceBaseDto | WorkspaceBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `WorkspaceBaseDto`
- **Returns (raw)**: `ApiResult[WorkspaceBaseDto, UpdateWorkspaceErrorBody]`
- **Error**: `UpdateWorkspaceErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 404, 409, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WorkspaceBaseDto` | `workfront/models/workspace_base_dto.py` |
| `WorkspaceBaseDtoDict` | `workfront/models/workspace_base_dto.py` |
| `UpdateWorkspaceErrorBody` | `workfront/errors/update_workspace_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

