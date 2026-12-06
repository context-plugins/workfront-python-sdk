<!-- Generated file — do not edit; regenerated with the SDK. -->

# Permissions — operations

Accessor: `client.permissions` · Source: `workfront/apis/permissions.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.permissions.create_access_request

- **Route**: `POST /v2/permissions/{resourceType}/{resourceId}/requests`
- **Signature**: `def create_access_request(resource_type: str, resource_id: str, *, body: CreateAccessRequestDto | CreateAccessRequestDtoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_type`, `resource_id`
- **Params**: `resource_type` — path `resourceType` · `resource_id` — path `resourceId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateAccessRequestErrorBody]`
- **Error**: `CreateAccessRequestErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateAccessRequestDto` | `workfront/models/create_access_request_dto.py` |
| `CreateAccessRequestDtoDict` | `workfront/models/create_access_request_dto.py` |
| `CreateAccessRequestErrorBody` | `workfront/errors/create_access_request_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.permissions.delete_access_requests

- **Route**: `DELETE /v2/permissions/{resourceType}/{resourceId}/requests`
- **Signature**: `def delete_access_requests(resource_type: str, resource_id: str, body: DeleteAccessRequestsDto | DeleteAccessRequestsDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_type`, `resource_id`, `body`
- **Params**: `resource_type` — path `resourceType` · `resource_id` — path `resourceId` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccessRequestsErrorBody]`
- **Error**: `DeleteAccessRequestsErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccessRequestsDto` | `workfront/models/delete_access_requests_dto.py` |
| `DeleteAccessRequestsDtoDict` | `workfront/models/delete_access_requests_dto.py` |
| `DeleteAccessRequestsErrorBody` | `workfront/errors/delete_access_requests_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.permissions.get_access_requests

- **Route**: `GET /v2/permissions/{resourceType}/{resourceId}/requests`
- **Signature**: `def get_access_requests(resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_type`, `resource_id`
- **Params**: `resource_type` — path `resourceType` · `resource_id` — path `resourceId`
- **Returns (parsed)**: `list[AccessRequestDto]`
- **Returns (raw)**: `ApiResult[list[AccessRequestDto], GetAccessRequestsErrorBody]`
- **Error**: `GetAccessRequestsErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AccessRequestDto` | `workfront/models/access_request_dto.py` |
| `GetAccessRequestsErrorBody` | `workfront/errors/get_access_requests_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.permissions.get_inheritance

- **Route**: `GET /v2/permissions/{resourceType}/{resourceId}/inheritance`
- **Signature**: `def get_inheritance(resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_type`, `resource_id`
- **Params**: `resource_type` — path `resourceType` · `resource_id` — path `resourceId`
- **Returns (parsed)**: `InheritanceDto`
- **Returns (raw)**: `ApiResult[InheritanceDto, GetInheritanceErrorBody]`
- **Error**: `GetInheritanceErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `InheritanceDto` | `workfront/models/inheritance_dto.py` |
| `GetInheritanceErrorBody` | `workfront/errors/get_inheritance_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.permissions.get_members

- **Route**: `GET /v2/permissions/{resourceType}/{resourceId}/members`
- **Signature**: `def get_members(resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_type`, `resource_id`
- **Params**: `resource_type` — path `resourceType` · `resource_id` — path `resourceId`
- **Returns (parsed)**: `list[MemberPermissionDto]`
- **Returns (raw)**: `ApiResult[list[MemberPermissionDto], GetMembersErrorBody]`
- **Error**: `GetMembersErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MemberPermissionDto` | `workfront/models/member_permission_dto.py` |
| `GetMembersErrorBody` | `workfront/errors/get_members_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.permissions.get_my_permissions

- **Route**: `GET /v2/permissions/{resourceType}/{resourceId}`
- **Signature**: `def get_my_permissions(resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_type`, `resource_id`
- **Params**: `resource_type` — path `resourceType` · `resource_id` — path `resourceId`
- **Returns (parsed)**: `PermissionDto`
- **Returns (raw)**: `ApiResult[PermissionDto, GetMyPermissionsErrorBody]`
- **Error**: `GetMyPermissionsErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PermissionDto` | `workfront/models/permission_dto.py` |
| `GetMyPermissionsErrorBody` | `workfront/errors/get_my_permissions_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

### client.permissions.update_members

- **Route**: `PATCH /v2/permissions/{resourceType}/{resourceId}/members`
- **Signature**: `def update_members(resource_type: str, resource_id: str, body: UpdateMembersRequestDto | UpdateMembersRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_type`, `resource_id`, `body`
- **Params**: `resource_type` — path `resourceType` · `resource_id` — path `resourceId` · `body` — JSON body
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateMembersErrorBody]`
- **Error**: `UpdateMembersErrorBody` — **Case A (typed)**
- **Error arms**: `V2ProblemDetail` [400, 401, 403, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateMembersRequestDto` | `workfront/models/update_members_request_dto.py` |
| `UpdateMembersRequestDtoDict` | `workfront/models/update_members_request_dto.py` |
| `UpdateMembersErrorBody` | `workfront/errors/update_members_error.py` |
| `V2ProblemDetail` | `workfront/models/v2_problem_detail.py` |

