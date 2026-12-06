# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [WorkfrontClient](workfront/client.py)

## Fields

> Source: [Fields](workfront/apis/fields.py)

<details>
<summary><code>def create_field(record_type_id: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FieldDto, CreateFieldErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new field in a record type. Subject to limits: max 500 fields per record type, max 20 long-text fields, max 20 formula fields, max 30 reference fields per record type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fields.with_raw_response.create_field("some example string", FieldDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FieldDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFieldErrorBody
```

**Async**

```python
result = await async_client.fields.with_raw_response.create_field("some example string", FieldDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FieldDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>body</code> | <code>[FieldDto](workfront/models/field_dto.py) \| [FieldDtoDict](workfront/models/field_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[FieldDto](workfront/models/field_dto.py), [CreateFieldErrorBody](workfront/errors/create_field_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FieldDto](workfront/models/field_dto.py)</code> -- Created

**On `Failure`**: `error` is <code>[CreateFieldErrorBody](workfront/errors/create_field_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_field(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteFieldErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a field by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fields.with_raw_response.delete_field("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFieldErrorBody
```

**Async**

```python
result = await async_client.fields.with_raw_response.delete_field("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the field to be deleted |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;None, [DeleteFieldErrorBody](workfront/errors/delete_field_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteFieldErrorBody](workfront/errors/delete_field_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_field(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FieldDto, GetFieldErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a field by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fields.with_raw_response.get_field("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FieldDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFieldErrorBody
```

**Async**

```python
result = await async_client.fields.with_raw_response.get_field("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FieldDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the field to be retrieved |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[FieldDto](workfront/models/field_dto.py), [GetFieldErrorBody](workfront/errors/get_field_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FieldDto](workfront/models/field_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetFieldErrorBody](workfront/errors/get_field_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_fields_by_record_type(record_type_id: str, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CursorResponseFieldDto, GetFieldsByRecordTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a cursor-paginated list of fields for a specific record type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fields.with_raw_response.get_fields_by_record_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseFieldDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFieldsByRecordTypeErrorBody
```

**Async**

```python
result = await async_client.fields.with_raw_response.get_fields_by_record_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseFieldDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFieldsByRecordTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>cursor</code> | <code>str \| None</code> | Cursor from the previous page response for fetching the next page<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (1-100, default 20)<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[CursorResponseFieldDto](workfront/models/cursor_response_field_dto.py), [GetFieldsByRecordTypeErrorBody](workfront/errors/get_fields_by_record_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CursorResponseFieldDto](workfront/models/cursor_response_field_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetFieldsByRecordTypeErrorBody](workfront/errors/get_fields_by_record_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_field(id_: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FieldDto, PatchFieldErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially update a field using PATCH (merge-patch semantics). Only provided fields will be updated; omitted fields remain unchanged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fields.with_raw_response.patch_field("some example string", FieldDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FieldDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchFieldErrorBody
```

**Async**

```python
result = await async_client.fields.with_raw_response.patch_field("some example string", FieldDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FieldDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the field to be patched |
| <code>body</code> | <code>[FieldDto](workfront/models/field_dto.py) \| [FieldDtoDict](workfront/models/field_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[FieldDto](workfront/models/field_dto.py), [PatchFieldErrorBody](workfront/errors/patch_field_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FieldDto](workfront/models/field_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[PatchFieldErrorBody](workfront/errors/patch_field_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_field(id_: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[FieldDto, UpdateFieldErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing field using PUT (full replacement). All fields not provided in the request will be set to null.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.fields.with_raw_response.update_field("some example string", FieldDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FieldDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFieldErrorBody
```

**Async**

```python
result = await async_client.fields.with_raw_response.update_field("some example string", FieldDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type FieldDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the field to be updated |
| <code>body</code> | <code>[FieldDto](workfront/models/field_dto.py) \| [FieldDtoDict](workfront/models/field_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[FieldDto](workfront/models/field_dto.py), [UpdateFieldErrorBody](workfront/errors/update_field_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[FieldDto](workfront/models/field_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[UpdateFieldErrorBody](workfront/errors/update_field_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Permissions

> Source: [Permissions](workfront/apis/permissions.py)

<details>
<summary><code>def create_access_request(resource_type: str, resource_id: str, *, body: CreateAccessRequestDto | CreateAccessRequestDtoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CreateAccessRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an access request for the current user on the given resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.permissions.with_raw_response.create_access_request("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessRequestErrorBody
```

**Async**

```python
result = await async_client.permissions.with_raw_response.create_access_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_type</code> | <code>str</code> | Type of resource (workspaces, record-types, records, views) |
| <code>resource_id</code> | <code>str</code> | ID of the resource |
| <code>body</code> | <code>[CreateAccessRequestDto](workfront/models/create_access_request_dto.py) \| [CreateAccessRequestDtoDict](workfront/models/create_access_request_dto.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;dict&#91;str, Any&#93;, [CreateAccessRequestErrorBody](workfront/errors/create_access_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Created

**On `Failure`**: `error` is <code>[CreateAccessRequestErrorBody](workfront/errors/create_access_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_access_requests(resource_type: str, resource_id: str, body: DeleteAccessRequestsDto | DeleteAccessRequestsDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAccessRequestsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Dismisses the specified access requests by ID. Requires MANAGE permission.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.permissions.with_raw_response.delete_access_requests(
    "some example string", "some example string", DeleteAccessRequestsDto(request_ids=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessRequestsErrorBody
```

**Async**

```python
result = await async_client.permissions.with_raw_response.delete_access_requests(
    "some example string", "some example string", DeleteAccessRequestsDto(request_ids=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessRequestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_type</code> | <code>str</code> | Type of resource (workspaces, record-types, records, views) |
| <code>resource_id</code> | <code>str</code> | ID of the resource |
| <code>body</code> | <code>[DeleteAccessRequestsDto](workfront/models/delete_access_requests_dto.py) \| [DeleteAccessRequestsDtoDict](workfront/models/delete_access_requests_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;None, [DeleteAccessRequestsErrorBody](workfront/errors/delete_access_requests_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAccessRequestsErrorBody](workfront/errors/delete_access_requests_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_access_requests(resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[AccessRequestDto], GetAccessRequestsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all pending access requests for the given resource. Requires MANAGE permission.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.permissions.with_raw_response.get_access_requests("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[AccessRequestDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessRequestsErrorBody
```

**Async**

```python
result = await async_client.permissions.with_raw_response.get_access_requests(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[AccessRequestDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccessRequestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_type</code> | <code>str</code> | Type of resource (workspaces, record-types, records, views) |
| <code>resource_id</code> | <code>str</code> | ID of the resource |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;list&#91;[AccessRequestDto](workfront/models/access_request_dto.py)&#93;, [GetAccessRequestsErrorBody](workfront/errors/get_access_requests_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[AccessRequestDto](workfront/models/access_request_dto.py)&#93;</code> -- OK

**On `Failure`**: `error` is <code>[GetAccessRequestsErrorBody](workfront/errors/get_access_requests_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_inheritance(resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[InheritanceDto, GetInheritanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns whether workspace members inherit their workspace-level access on the record type. Only valid for record-types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.permissions.with_raw_response.get_inheritance("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InheritanceDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInheritanceErrorBody
```

**Async**

```python
result = await async_client.permissions.with_raw_response.get_inheritance("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type InheritanceDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInheritanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_type</code> | <code>str</code> | Type of resource (must be record-types) |
| <code>resource_id</code> | <code>str</code> | ID of the resource |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[InheritanceDto](workfront/models/inheritance_dto.py), [GetInheritanceErrorBody](workfront/errors/get_inheritance_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[InheritanceDto](workfront/models/inheritance_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetInheritanceErrorBody](workfront/errors/get_inheritance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_members(resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[MemberPermissionDto], GetMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all subjects (users, groups, teams) that have an explicit sharing relation on the resource. Requires MANAGE permission.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.permissions.with_raw_response.get_members("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[MemberPermissionDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembersErrorBody
```

**Async**

```python
result = await async_client.permissions.with_raw_response.get_members("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[MemberPermissionDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_type</code> | <code>str</code> | Type of resource (workspaces, record-types, records, views) |
| <code>resource_id</code> | <code>str</code> | ID of the resource |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;list&#91;[MemberPermissionDto](workfront/models/member_permission_dto.py)&#93;, [GetMembersErrorBody](workfront/errors/get_members_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[MemberPermissionDto](workfront/models/member_permission_dto.py)&#93;</code> -- OK

**On `Failure`**: `error` is <code>[GetMembersErrorBody](workfront/errors/get_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_my_permissions(resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PermissionDto, GetMyPermissionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current user's effective canView, canEdit, canDelete, and canAdd flags for the given resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.permissions.with_raw_response.get_my_permissions("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PermissionDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMyPermissionsErrorBody
```

**Async**

```python
result = await async_client.permissions.with_raw_response.get_my_permissions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PermissionDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMyPermissionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_type</code> | <code>str</code> | Type of resource (workspaces, record-types, records, views) |
| <code>resource_id</code> | <code>str</code> | ID of the resource |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[PermissionDto](workfront/models/permission_dto.py), [GetMyPermissionsErrorBody](workfront/errors/get_my_permissions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PermissionDto](workfront/models/permission_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetMyPermissionsErrorBody](workfront/errors/get_my_permissions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_members(resource_type: str, resource_id: str, body: UpdateMembersRequestDto | UpdateMembersRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateMembersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Grants new roles, changes existing roles, or revokes access for the provided subjects. Requires MANAGE permission.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.permissions.with_raw_response.update_members(
    "some example string", "some example string", UpdateMembersRequestDto()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMembersErrorBody
```

**Async**

```python
result = await async_client.permissions.with_raw_response.update_members(
    "some example string", "some example string", UpdateMembersRequestDto()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMembersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_type</code> | <code>str</code> | Type of resource (workspaces, record-types, records, views) |
| <code>resource_id</code> | <code>str</code> | ID of the resource |
| <code>body</code> | <code>[UpdateMembersRequestDto](workfront/models/update_members_request_dto.py) \| [UpdateMembersRequestDtoDict](workfront/models/update_members_request_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;None, [UpdateMembersErrorBody](workfront/errors/update_members_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateMembersErrorBody](workfront/errors/update_members_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RecordTypes

> Source: [RecordTypes](workfront/apis/record_types.py)

<details>
<summary><code>def create_record_type(workspace_id: str, body: RecordTypeBaseDto | RecordTypeBaseDtoDict, *, section_index: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordTypeDto2, CreateRecordTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new record type in a workspace. Subject to limits: max 100 record types per workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.record_types.with_raw_response.create_record_type(
    "some example string", RecordTypeBaseDto(display_name="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordTypeDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRecordTypeErrorBody
```

**Async**

```python
result = await async_client.record_types.with_raw_response.create_record_type(
    "some example string", RecordTypeBaseDto(display_name="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordTypeDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRecordTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | ID of the workspace |
| <code>body</code> | <code>[RecordTypeBaseDto](workfront/models/record_type_base_dto.py) \| [RecordTypeBaseDtoDict](workfront/models/record_type_base_dto.py)</code> | The request body. |
| <code>section_index</code> | <code>int \| None</code> | Zero-based index of the section to add the record type to. Defaults to 0 (first section).<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordTypeDto2](workfront/models/record_type_dto2.py), [CreateRecordTypeErrorBody](workfront/errors/create_record_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordTypeDto2](workfront/models/record_type_dto2.py)</code> -- Created

**On `Failure`**: `error` is <code>[CreateRecordTypeErrorBody](workfront/errors/create_record_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_record_type(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRecordTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a record type and all its associated data, fields, and records. This action is irreversible.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.record_types.with_raw_response.delete_record_type("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRecordTypeErrorBody
```

**Async**

```python
result = await async_client.record_types.with_raw_response.delete_record_type("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRecordTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record type to be deleted |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;None, [DeleteRecordTypeErrorBody](workfront/errors/delete_record_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRecordTypeErrorBody](workfront/errors/delete_record_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_record_type_from_workspace(workspace_id: str, record_type_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DetachRecordTypeFromWorkspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove a dynamic (global) record type usage from a workspace. The underlying global record type and its data are preserved; only the workspace association is removed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.record_types.with_raw_response.detach_record_type_from_workspace(
    "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachRecordTypeFromWorkspaceErrorBody
```

**Async**

```python
result = await async_client.record_types.with_raw_response.detach_record_type_from_workspace(
    "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DetachRecordTypeFromWorkspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | ID of the workspace |
| <code>record_type_id</code> | <code>str</code> | ID of the record type to detach |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;None, [DetachRecordTypeFromWorkspaceErrorBody](workfront/errors/detach_record_type_from_workspace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DetachRecordTypeFromWorkspaceErrorBody](workfront/errors/detach_record_type_from_workspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_global_record_types(workspace_id: str, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CursorResponseRecordTypeDto, GetGlobalRecordTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a cursor-paginated list of global record types available to attach to a specific workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.record_types.with_raw_response.get_global_record_types("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseRecordTypeDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGlobalRecordTypesErrorBody
```

**Async**

```python
result = await async_client.record_types.with_raw_response.get_global_record_types("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseRecordTypeDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGlobalRecordTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | ID of the workspace |
| <code>cursor</code> | <code>str \| None</code> | Cursor from the previous page response for fetching the next page<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (1-100, default 20)<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[CursorResponseRecordTypeDto](workfront/models/cursor_response_record_type_dto.py), [GetGlobalRecordTypesErrorBody](workfront/errors/get_global_record_types_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CursorResponseRecordTypeDto](workfront/models/cursor_response_record_type_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetGlobalRecordTypesErrorBody](workfront/errors/get_global_record_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_record_type(id_: str, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordTypeDto, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a specific record type by its ID along with optional attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.record_types.with_raw_response.get_record_type("some example string", attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordTypeDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.record_types.with_raw_response.get_record_type("some example string", attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordTypeDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record type to be retrieved |
| <code>attributes</code> | <code>list&#91;str&#93; \| None</code> | List of attributes to be included in the response<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordTypeDto](workfront/models/record_type_dto.py), [RawError](workfront/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordTypeDto](workfront/models/record_type_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](workfront/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_record_types(workspace_id: str, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[RecordTypeDto], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a list of record types associated with a specified workspace. If a user has view access to workspaces, they gain visibility into all record types.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.record_types.with_raw_response.get_record_types("some example string", attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[RecordTypeDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.record_types.with_raw_response.get_record_types("some example string", attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[RecordTypeDto]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | ID of the workspace |
| <code>attributes</code> | <code>list&#91;str&#93; \| None</code> | List of attributes to be included in the response<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;list&#91;[RecordTypeDto](workfront/models/record_type_dto.py)&#93;, [RawError](workfront/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[RecordTypeDto](workfront/models/record_type_dto.py)&#93;</code> -- OK

**On `Failure`**: `error` is <code>[RawError](workfront/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_record_types_by_workspace(workspace_id: str, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CursorResponseRecordTypeDto, GetRecordTypesByWorkspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a cursor-paginated list of record types for a specific workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.record_types.with_raw_response.get_record_types_by_workspace("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseRecordTypeDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecordTypesByWorkspaceErrorBody
```

**Async**

```python
result = await async_client.record_types.with_raw_response.get_record_types_by_workspace("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseRecordTypeDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecordTypesByWorkspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>workspace_id</code> | <code>str</code> | ID of the workspace |
| <code>cursor</code> | <code>str \| None</code> | Cursor from the previous page response for fetching the next page<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (1-100, default 20)<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[CursorResponseRecordTypeDto](workfront/models/cursor_response_record_type_dto.py), [GetRecordTypesByWorkspaceErrorBody](workfront/errors/get_record_types_by_workspace_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CursorResponseRecordTypeDto](workfront/models/cursor_response_record_type_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetRecordTypesByWorkspaceErrorBody](workfront/errors/get_record_types_by_workspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v2_record_types_by_id(id_: str, *, scope_workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordTypeDto2, GetV2RecordTypesByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a record type by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.record_types.with_raw_response.get_v2_record_types_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordTypeDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2RecordTypesByIdErrorBody
```

**Async**

```python
result = await async_client.record_types.with_raw_response.get_v2_record_types_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordTypeDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2RecordTypesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record type to be retrieved |
| <code>scope_workspace_id</code> | <code>str \| None</code> | ID of the workspace to scope dynamic field resolution for global/dynamic record types<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordTypeDto2](workfront/models/record_type_dto2.py), [GetV2RecordTypesByIdErrorBody](workfront/errors/get_v2_record_types_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordTypeDto2](workfront/models/record_type_dto2.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetV2RecordTypesByIdErrorBody](workfront/errors/get_v2_record_types_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_record_type(id_: str, body: RecordTypeDto2 | RecordTypeDto2Dict, *, scope_workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordTypeDto2, PatchRecordTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially update a record type using PATCH (merge-patch semantics). Only provided fields will be updated; omitted fields remain unchanged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.record_types.with_raw_response.patch_record_type(
    "some example string", RecordTypeDto2(display_name="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordTypeDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchRecordTypeErrorBody
```

**Async**

```python
result = await async_client.record_types.with_raw_response.patch_record_type(
    "some example string", RecordTypeDto2(display_name="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordTypeDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchRecordTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record type to be patched |
| <code>body</code> | <code>[RecordTypeDto2](workfront/models/record_type_dto2.py) \| [RecordTypeDto2Dict](workfront/models/record_type_dto2.py)</code> | The request body. |
| <code>scope_workspace_id</code> | <code>str \| None</code> | For global record types, the workspace whose default-permission rule is set when permissionSettings is provided. Defaults to the primary workspace; ignored for regular record types.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordTypeDto2](workfront/models/record_type_dto2.py), [PatchRecordTypeErrorBody](workfront/errors/patch_record_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordTypeDto2](workfront/models/record_type_dto2.py)</code> -- OK

**On `Failure`**: `error` is <code>[PatchRecordTypeErrorBody](workfront/errors/patch_record_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_record_type(id_: str, body: RecordTypeDto2 | RecordTypeDto2Dict, *, scope_workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordTypeDto2, UpdateRecordTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing record type using PUT (full replacement). All fields not provided in the request will be set to null.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.record_types.with_raw_response.update_record_type(
    "some example string", RecordTypeDto2(display_name="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordTypeDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRecordTypeErrorBody
```

**Async**

```python
result = await async_client.record_types.with_raw_response.update_record_type(
    "some example string", RecordTypeDto2(display_name="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordTypeDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRecordTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record type to be updated |
| <code>body</code> | <code>[RecordTypeDto2](workfront/models/record_type_dto2.py) \| [RecordTypeDto2Dict](workfront/models/record_type_dto2.py)</code> | The request body. |
| <code>scope_workspace_id</code> | <code>str \| None</code> | For global record types, the workspace whose default-permission rule is set when permissionSettings is provided. Defaults to the primary workspace; ignored for regular record types.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordTypeDto2](workfront/models/record_type_dto2.py), [UpdateRecordTypeErrorBody](workfront/errors/update_record_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordTypeDto2](workfront/models/record_type_dto2.py)</code> -- OK

**On `Failure`**: `error` is <code>[UpdateRecordTypeErrorBody](workfront/errors/update_record_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Records

> Source: [Records](workfront/apis/records.py)

<details>
<summary><code>def bulk_create_records(record_type_id: str, body: list[RecordBaseDto | RecordBaseDtoDict], *, aliased: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordBulkResponseDto, BulkCreateRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create multiple records in a record type in a single request. Limited to 100 records per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.bulk_create_records("some example string", [RecordBaseDto()])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordBulkResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BulkCreateRecordsErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.bulk_create_records("some example string", [RecordBaseDto()])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordBulkResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BulkCreateRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>body</code> | <code>list&#91;[RecordBaseDto](workfront/models/record_base_dto.py) \| [RecordBaseDtoDict](workfront/models/record_base_dto.py)&#93;</code> | The request body. |
| <code>aliased</code> | <code>bool \| None</code> | Flag to include alias support in response (field keys will be aliases instead of IDs)<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordBulkResponseDto](workfront/models/record_bulk_response_dto.py), [BulkCreateRecordsErrorBody](workfront/errors/bulk_create_records_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordBulkResponseDto](workfront/models/record_bulk_response_dto.py)</code> -- All items created successfully

**On `Failure`**: `error` is <code>[BulkCreateRecordsErrorBody](workfront/errors/bulk_create_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def bulk_delete_records(record_type_id: str, body: BulkDeleteRequestDto | BulkDeleteRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordBulkResponseDto, BulkDeleteRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete multiple records by their IDs in a single request. Limited to 100 records per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.bulk_delete_records(
    "some example string", BulkDeleteRequestDto(ids=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordBulkResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BulkDeleteRecordsErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.bulk_delete_records(
    "some example string", BulkDeleteRequestDto(ids=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordBulkResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BulkDeleteRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>body</code> | <code>[BulkDeleteRequestDto](workfront/models/bulk_delete_request_dto.py) \| [BulkDeleteRequestDtoDict](workfront/models/bulk_delete_request_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordBulkResponseDto](workfront/models/record_bulk_response_dto.py), [BulkDeleteRecordsErrorBody](workfront/errors/bulk_delete_records_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordBulkResponseDto](workfront/models/record_bulk_response_dto.py)</code> -- All items deleted successfully

**On `Failure`**: `error` is <code>[BulkDeleteRecordsErrorBody](workfront/errors/bulk_delete_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def bulk_patch_records(record_type_id: str, body: list[RecordBaseDto | RecordBaseDtoDict], *, aliased: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordBulkResponseDto, BulkPatchRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially update multiple records using PATCH semantics (merge-patch). Only provided fields are updated; omitted fields remain unchanged. Each record must include an id. Limited to 100 records per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.bulk_patch_records("some example string", [RecordBaseDto()])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordBulkResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BulkPatchRecordsErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.bulk_patch_records("some example string", [RecordBaseDto()])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordBulkResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BulkPatchRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>body</code> | <code>list&#91;[RecordBaseDto](workfront/models/record_base_dto.py) \| [RecordBaseDtoDict](workfront/models/record_base_dto.py)&#93;</code> | The request body. |
| <code>aliased</code> | <code>bool \| None</code> | Flag to include alias support in response (field keys will be aliases instead of IDs)<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordBulkResponseDto](workfront/models/record_bulk_response_dto.py), [BulkPatchRecordsErrorBody](workfront/errors/bulk_patch_records_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordBulkResponseDto](workfront/models/record_bulk_response_dto.py)</code> -- All items patched successfully

**On `Failure`**: `error` is <code>[BulkPatchRecordsErrorBody](workfront/errors/bulk_patch_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def bulk_update_records(record_type_id: str, body: list[RecordBaseDto | RecordBaseDtoDict], *, aliased: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordBulkResponseDto, BulkUpdateRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update multiple records using PUT semantics (full replacement). All fields not provided will be set to null. Each record must include an id. Limited to 100 records per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.bulk_update_records("some example string", [RecordBaseDto()])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordBulkResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BulkUpdateRecordsErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.bulk_update_records("some example string", [RecordBaseDto()])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordBulkResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BulkUpdateRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>body</code> | <code>list&#91;[RecordBaseDto](workfront/models/record_base_dto.py) \| [RecordBaseDtoDict](workfront/models/record_base_dto.py)&#93;</code> | The request body. |
| <code>aliased</code> | <code>bool \| None</code> | Flag to include alias support in response (field keys will be aliases instead of IDs)<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordBulkResponseDto](workfront/models/record_bulk_response_dto.py), [BulkUpdateRecordsErrorBody](workfront/errors/bulk_update_records_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordBulkResponseDto](workfront/models/record_bulk_response_dto.py)</code> -- All items updated successfully

**On `Failure`**: `error` is <code>[BulkUpdateRecordsErrorBody](workfront/errors/bulk_update_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_record(body: RecordDto | RecordDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordDto, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new record with the given details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.create_record(RecordDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.records.with_raw_response.create_record(RecordDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RecordDto](workfront/models/record_dto.py) \| [RecordDtoDict](workfront/models/record_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordDto](workfront/models/record_dto.py), [RawError](workfront/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordDto](workfront/models/record_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](workfront/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_record(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a specific record by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.delete_record("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.records.with_raw_response.delete_record("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record to be deleted |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;None, [RawError](workfront/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](workfront/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_thumbnail(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteThumbnailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove the record's thumbnail. Idempotent — succeeds with 204 even when no thumbnail is set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.delete_thumbnail("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThumbnailErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.delete_thumbnail("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteThumbnailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;None, [DeleteThumbnailErrorBody](workfront/errors/delete_thumbnail_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteThumbnailErrorBody](workfront/errors/delete_thumbnail_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_v2_records_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteV2RecordsByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a record by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.delete_v2_records_by_id("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteV2RecordsByIdErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.delete_v2_records_by_id("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteV2RecordsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record to be deleted |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;None, [DeleteV2RecordsByIdErrorBody](workfront/errors/delete_v2_records_by_id_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteV2RecordsByIdErrorBody](workfront/errors/delete_v2_records_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_history(id_: str, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CursorResponseHistoryEntryDto, GetHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a cursor-paginated list of field change events for a specific record.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.get_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseHistoryEntryDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHistoryErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.get_history("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseHistoryEntryDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record |
| <code>cursor</code> | <code>str \| None</code> | Cursor from the previous page response for fetching the next page<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (1-50, default 20)<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[CursorResponseHistoryEntryDto](workfront/models/cursor_response_history_entry_dto.py), [GetHistoryErrorBody](workfront/errors/get_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CursorResponseHistoryEntryDto](workfront/models/cursor_response_history_entry_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetHistoryErrorBody](workfront/errors/get_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_record(id_: str, *, aliased: bool | None = None, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordDto, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a specific record by its ID along with optional attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.get_record("some example string", attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.records.with_raw_response.get_record("some example string", attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record to be retrieved |
| <code>aliased</code> | <code>bool \| None</code> | Flag to include alias support<br>**Default**: <code>None</code> |
| <code>attributes</code> | <code>list&#91;str&#93; \| None</code> | List of attributes to be included in the response<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordDto](workfront/models/record_dto.py), [RawError](workfront/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordDto](workfront/models/record_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](workfront/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_records_by_record_type(record_type_id: str, *, page: int | None = 0, size: int | None = 20, sort: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PageRecordDto, GetRecordsByRecordTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a page-based paginated list of records for a specific record type. Uses standard page/size query parameters (default page=0, size=20, sorted by createdAt).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.get_records_by_record_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PageRecordDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecordsByRecordTypeErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.get_records_by_record_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PageRecordDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRecordsByRecordTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>page</code> | <code>int \| None</code> | Zero-based page index (0..N)<br>**Default**: <code>0</code> |
| <code>size</code> | <code>int \| None</code> | The size of the page to be returned<br>**Default**: <code>20</code> |
| <code>sort</code> | <code>list&#91;str&#93; \| None</code> | Sorting criteria in the format: property,(asc\|desc). Default sort order is ascending. Multiple sort criteria are supported.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[PageRecordDto](workfront/models/page_record_dto.py), [GetRecordsByRecordTypeErrorBody](workfront/errors/get_records_by_record_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PageRecordDto](workfront/models/page_record_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetRecordsByRecordTypeErrorBody](workfront/errors/get_records_by_record_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v2_record_types_by_record_type_id_records_search(record_type_id: str, *, record_type_alias: str | None = None, aliased: bool | None = False, filter_: str | None = None, grouping_field_ids: list[str] | None = None, scope_workspace_ids: list[str] | None = None, global_record_type_workspace_field_id: str | None = None, field_ids: list[str] | None = None, field_aliases: list[str] | None = None, page: int | None = 0, size: int | None = 100, sort: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordSearchPageDto, GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search records using query parameters. Accepts a JSON filter string using the composite filter pattern, field projection, and alias-based field access. Returns page-based paginated records along with group information.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.get_v2_record_types_by_record_type_id_records_search(
    "some example string",
    grouping_field_ids=["F693ab1c96f11ea3f4175e000,F693ab1c96f11ea3f4175e001"],
    scope_workspace_ids=["Ws123,Ws456"],
    global_record_type_workspace_field_id="F693ab1c96f11ea3f4175e717",
    field_ids=["F693ab1c96f11ea3f4175e710,F693ab1c96f11ea3f4175e711"],
    field_aliases=["name,description"],
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordSearchPageDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.get_v2_record_types_by_record_type_id_records_search(
    "some example string",
    grouping_field_ids=["F693ab1c96f11ea3f4175e000,F693ab1c96f11ea3f4175e001"],
    scope_workspace_ids=["Ws123,Ws456"],
    global_record_type_workspace_field_id="F693ab1c96f11ea3f4175e717",
    field_ids=["F693ab1c96f11ea3f4175e710,F693ab1c96f11ea3f4175e711"],
    field_aliases=["name,description"],
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordSearchPageDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>record_type_alias</code> | <code>str \| None</code> | Alias of the record type<br>**Default**: <code>None</code> |
| <code>aliased</code> | <code>bool \| None</code> | Flag to include alias support in response (field keys will be aliases instead of IDs)<br>**Default**: <code>False</code> |
| <code>filter_</code> | <code>str \| None</code> | JSON filter using the composite filter pattern. Example: {"operator":"AND","conditions":[{"fieldId":"status","condition":"IS","value":"Active"}]}<br>**Default**: <code>None</code> |
| <code>grouping_field_ids</code> | <code>list&#91;str&#93; \| None</code> | List of field IDs to group results by<br>**Default**: <code>None</code> |
| <code>scope_workspace_ids</code> | <code>list&#91;str&#93; \| None</code> | List of workspace IDs to scope the search to (for global record types)<br>**Default**: <code>None</code> |
| <code>global_record_type_workspace_field_id</code> | <code>str \| None</code> | ID of the global record type workspace field (for global record types)<br>**Default**: <code>None</code> |
| <code>field_ids</code> | <code>list&#91;str&#93; \| None</code> | List of field IDs to include in the record's data<br>**Default**: <code>None</code> |
| <code>field_aliases</code> | <code>list&#91;str&#93; \| None</code> | List of field aliases to include in the record's data<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Zero-based page index (0..N)<br>**Default**: <code>0</code> |
| <code>size</code> | <code>int \| None</code> | The size of the page to be returned<br>**Default**: <code>100</code> |
| <code>sort</code> | <code>list&#91;str&#93; \| None</code> | Sorting criteria in the format: property,(asc\|desc). Default sort order is ascending. Multiple sort criteria are supported.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordSearchPageDto](workfront/models/record_search_page_dto.py), [GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody](workfront/errors/get_v2_record_types_by_record_type_id_records_search_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordSearchPageDto](workfront/models/record_search_page_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody](workfront/errors/get_v2_record_types_by_record_type_id_records_search_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v2_records_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordDto2, GetV2RecordsByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a record by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.get_v2_records_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2RecordsByIdErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.get_v2_records_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2RecordsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record to be retrieved |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordDto2](workfront/models/record_dto2.py), [GetV2RecordsByIdErrorBody](workfront/errors/get_v2_records_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordDto2](workfront/models/record_dto2.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetV2RecordsByIdErrorBody](workfront/errors/get_v2_records_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def move_records(record_type_id: str, body: MoveRecordsRequestDto | MoveRecordsRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordBulkResponseDto, MoveRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reorder one or more records within a record type by specifying where to place them. Provide exactly one of putAfterRecordId (place after) or putBeforeRecordId (place before). Maximum 100 records per request. Requires EDIT permission on the record type. Move is all-or-nothing: on failure, no records are reordered.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.move_records(
    "some example string", MoveRecordsRequestDto(record_ids=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordBulkResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MoveRecordsErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.move_records(
    "some example string", MoveRecordsRequestDto(record_ids=["some example string"])
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordBulkResponseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MoveRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>body</code> | <code>[MoveRecordsRequestDto](workfront/models/move_records_request_dto.py) \| [MoveRecordsRequestDtoDict](workfront/models/move_records_request_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordBulkResponseDto](workfront/models/record_bulk_response_dto.py), [MoveRecordsErrorBody](workfront/errors/move_records_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordBulkResponseDto](workfront/models/record_bulk_response_dto.py)</code> -- All items moved successfully

**On `Failure`**: `error` is <code>[MoveRecordsErrorBody](workfront/errors/move_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_record(id_: str, body: RecordBaseDto | RecordBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordDto2, PatchRecordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially update an existing record using PATCH (merge-patch semantics). Only provided fields will be updated; omitted fields remain unchanged. Setting a field value to JSON null (e.g. {"data":{"F123":null}}) explicitly clears that field; omitting the key leaves the field untouched. For list-type fields (connections, multi-select), you can use operational updates: [{"op": "add", "value": [...]}, {"op": "remove", "value": [...]}].

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.patch_record("some example string", RecordBaseDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchRecordErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.patch_record("some example string", RecordBaseDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchRecordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record to be patched |
| <code>body</code> | <code>[RecordBaseDto](workfront/models/record_base_dto.py) \| [RecordBaseDtoDict](workfront/models/record_base_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordDto2](workfront/models/record_dto2.py), [PatchRecordErrorBody](workfront/errors/patch_record_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordDto2](workfront/models/record_dto2.py)</code> -- OK

**On `Failure`**: `error` is <code>[PatchRecordErrorBody](workfront/errors/patch_record_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v2_record_types_by_record_type_id_records(record_type_id: str, body: RecordBaseDto | RecordBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordDto2, PostV2RecordTypesByRecordTypeIdRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new record in a record type. Subject to limits: max 25,000 records per record type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.post_v2_record_types_by_record_type_id_records(
    "some example string", RecordBaseDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostV2RecordTypesByRecordTypeIdRecordsErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.post_v2_record_types_by_record_type_id_records(
    "some example string", RecordBaseDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostV2RecordTypesByRecordTypeIdRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>body</code> | <code>[RecordBaseDto](workfront/models/record_base_dto.py) \| [RecordBaseDtoDict](workfront/models/record_base_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordDto2](workfront/models/record_dto2.py), [PostV2RecordTypesByRecordTypeIdRecordsErrorBody](workfront/errors/post_v2_record_types_by_record_type_id_records_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordDto2](workfront/models/record_dto2.py)</code> -- Created

**On `Failure`**: `error` is <code>[PostV2RecordTypesByRecordTypeIdRecordsErrorBody](workfront/errors/post_v2_record_types_by_record_type_id_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 422, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_v2_record_types_by_record_type_id_records_search(record_type_id: str, body: RecordSearchRequestDto | RecordSearchRequestDtoDict, *, aliased: bool | None = False, field_ids: list[str] | None = None, field_aliases: list[str] | None = None, page: int | None = 0, size: int | None = 100, sort: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordSearchPageDto, PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search records using the composite filter pattern with strongly-typed conditions. Supports recursive AND/OR filter nesting, sorting, grouping, field projection, and alias-based field access. Returns page-based paginated records along with group information.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.post_v2_record_types_by_record_type_id_records_search(
    "some example string",
    RecordSearchRequestDto(),
    field_ids=["F693ab1c96f11ea3f4175e710,F693ab1c96f11ea3f4175e711"],
    field_aliases=["name,description"],
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordSearchPageDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.post_v2_record_types_by_record_type_id_records_search(
    "some example string",
    RecordSearchRequestDto(),
    field_ids=["F693ab1c96f11ea3f4175e710,F693ab1c96f11ea3f4175e711"],
    field_aliases=["name,description"],
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordSearchPageDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>body</code> | <code>[RecordSearchRequestDto](workfront/models/record_search_request_dto.py) \| [RecordSearchRequestDtoDict](workfront/models/record_search_request_dto.py)</code> | The request body. |
| <code>aliased</code> | <code>bool \| None</code> | Flag to include alias support in response (field keys will be aliases instead of IDs)<br>**Default**: <code>False</code> |
| <code>field_ids</code> | <code>list&#91;str&#93; \| None</code> | List of field IDs to include in the record's data<br>**Default**: <code>None</code> |
| <code>field_aliases</code> | <code>list&#91;str&#93; \| None</code> | List of field aliases to include in the record's data<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Zero-based page index (0..N)<br>**Default**: <code>0</code> |
| <code>size</code> | <code>int \| None</code> | The size of the page to be returned<br>**Default**: <code>100</code> |
| <code>sort</code> | <code>list&#91;str&#93; \| None</code> | Sorting criteria in the format: property,(asc\|desc). Default sort order is ascending. Multiple sort criteria are supported.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordSearchPageDto](workfront/models/record_search_page_dto.py), [PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody](workfront/errors/post_v2_record_types_by_record_type_id_records_search_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordSearchPageDto](workfront/models/record_search_page_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody](workfront/errors/post_v2_record_types_by_record_type_id_records_search_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_v2_records_by_id(id_: str, body: RecordBaseDto | RecordBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordDto2, PutV2RecordsByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing record using PUT (full replacement). All fields not provided in the request will be set to null.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.put_v2_records_by_id("some example string", RecordBaseDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutV2RecordsByIdErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.put_v2_records_by_id("some example string", RecordBaseDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutV2RecordsByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record to be updated |
| <code>body</code> | <code>[RecordBaseDto](workfront/models/record_base_dto.py) \| [RecordBaseDtoDict](workfront/models/record_base_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordDto2](workfront/models/record_dto2.py), [PutV2RecordsByIdErrorBody](workfront/errors/put_v2_records_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordDto2](workfront/models/record_dto2.py)</code> -- OK

**On `Failure`**: `error` is <code>[PutV2RecordsByIdErrorBody](workfront/errors/put_v2_records_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 422, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_records_get(*, record_type_id: str | None = None, record_type_alias: str | None = None, aliased: bool | None = None, filters: str | None = None, grouping_field_ids: list[str] | None = None, offset: int | None = 0, limit: int | None = 500, row_order_view_id: str | None = None, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GroupedRecordsDto, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search for records based on specific field values.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.search_records_get(attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GroupedRecordsDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.records.with_raw_response.search_records_get(attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GroupedRecordsDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str \| None</code> | Id of the record type<br>**Default**: <code>None</code> |
| <code>record_type_alias</code> | <code>str \| None</code> | Alias of the record type<br>**Default**: <code>None</code> |
| <code>aliased</code> | <code>bool \| None</code> | Flag to include alias support<br>**Default**: <code>None</code> |
| <code>filters</code> | <code>str \| None</code> | Filters<br>**Default**: <code>None</code> |
| <code>grouping_field_ids</code> | <code>list&#91;str&#93; \| None</code> | Grouping field ids<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>int \| None</code> | Offset<br>**Default**: <code>0</code> |
| <code>limit</code> | <code>int \| None</code> | Limit<br>**Default**: <code>500</code> |
| <code>row_order_view_id</code> | <code>str \| None</code> | Row order view id<br>**Default**: <code>None</code> |
| <code>attributes</code> | <code>list&#91;str&#93; \| None</code> | List of attributes to be included in the response<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[GroupedRecordsDto](workfront/models/grouped_records_dto.py), [RawError](workfront/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[GroupedRecordsDto](workfront/models/grouped_records_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](workfront/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_records_post(body: RecordSearchDto | RecordSearchDtoDict, *, record_type_alias: str | None = None, aliased: bool | None = None, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GroupedRecordsDto, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search for records based on specific field values.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.search_records_post(RecordSearchDto(), attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GroupedRecordsDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.records.with_raw_response.search_records_post(RecordSearchDto(), attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GroupedRecordsDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[RecordSearchDto](workfront/models/record_search_dto.py) \| [RecordSearchDtoDict](workfront/models/record_search_dto.py)</code> | The request body. |
| <code>record_type_alias</code> | <code>str \| None</code> | Alias of the record type<br>**Default**: <code>None</code> |
| <code>aliased</code> | <code>bool \| None</code> | Flag to include alias support<br>**Default**: <code>None</code> |
| <code>attributes</code> | <code>list&#91;str&#93; \| None</code> | List of attributes to be included in the response<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[GroupedRecordsDto](workfront/models/grouped_records_dto.py), [RawError](workfront/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[GroupedRecordsDto](workfront/models/grouped_records_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](workfront/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_record(id_: str, body: RecordDto | RecordDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordDto, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing record with the given ID and details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.update_record("some example string", RecordDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.records.with_raw_response.update_record("some example string", RecordDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record to be updated |
| <code>body</code> | <code>[RecordDto](workfront/models/record_dto.py) \| [RecordDtoDict](workfront/models/record_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordDto](workfront/models/record_dto.py), [RawError](workfront/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordDto](workfront/models/record_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](workfront/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upload_thumbnail(id_: str, file: FileInput, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RecordDto2, UploadThumbnailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replace the record's thumbnail with the uploaded image. Each successful upload produces a new URL, even for identical content.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.records.with_raw_response.upload_thumbnail("some example string", Path("path/to/file.bin"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadThumbnailErrorBody
```

**Async**

```python
result = await async_client.records.with_raw_response.upload_thumbnail("some example string", Path("path/to/file.bin"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RecordDto2
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadThumbnailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the record |
| <code>file</code> | <code>FileInput</code> | PNG or JPEG image file |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[RecordDto2](workfront/models/record_dto2.py), [UploadThumbnailErrorBody](workfront/errors/upload_thumbnail_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RecordDto2](workfront/models/record_dto2.py)</code> -- Thumbnail uploaded

**On `Failure`**: `error` is <code>[UploadThumbnailErrorBody](workfront/errors/upload_thumbnail_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 413, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Views

> Source: [Views](workfront/apis/views.py)

<details>
<summary><code>def create_view(record_type_id: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ViewDto, CreateViewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new view for a record type. Subject to limits: max 100 personal views per record type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.views.with_raw_response.create_view(
    "some example string", ViewDto(name="some example string", type_=TypeWorkfrontPlanningApiVersion2ViewsApi.TABLE)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ViewDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateViewErrorBody
```

**Async**

```python
result = await async_client.views.with_raw_response.create_view(
    "some example string", ViewDto(name="some example string", type_=TypeWorkfrontPlanningApiVersion2ViewsApi.TABLE)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ViewDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateViewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>body</code> | <code>[ViewDto](workfront/models/view_dto.py) \| [ViewDtoDict](workfront/models/view_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[ViewDto](workfront/models/view_dto.py), [CreateViewErrorBody](workfront/errors/create_view_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ViewDto](workfront/models/view_dto.py)</code> -- Created

**On `Failure`**: `error` is <code>[CreateViewErrorBody](workfront/errors/create_view_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_view(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteViewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a view by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.views.with_raw_response.delete_view("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteViewErrorBody
```

**Async**

```python
result = await async_client.views.with_raw_response.delete_view("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteViewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the view to be deleted |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;None, [DeleteViewErrorBody](workfront/errors/delete_view_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteViewErrorBody](workfront/errors/delete_view_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_view(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ViewDto, GetViewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a view by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.views.with_raw_response.get_view("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ViewDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetViewErrorBody
```

**Async**

```python
result = await async_client.views.with_raw_response.get_view("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ViewDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetViewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the view to be retrieved |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[ViewDto](workfront/models/view_dto.py), [GetViewErrorBody](workfront/errors/get_view_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ViewDto](workfront/models/view_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetViewErrorBody](workfront/errors/get_view_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_views_by_record_type(record_type_id: str, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CursorResponseViewDto, GetViewsByRecordTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a cursor-paginated list of views for a specific record type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.views.with_raw_response.get_views_by_record_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseViewDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetViewsByRecordTypeErrorBody
```

**Async**

```python
result = await async_client.views.with_raw_response.get_views_by_record_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseViewDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetViewsByRecordTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>record_type_id</code> | <code>str</code> | ID of the record type |
| <code>cursor</code> | <code>str \| None</code> | Cursor from the previous page response for fetching the next page<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (1-100, default 20)<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[CursorResponseViewDto](workfront/models/cursor_response_view_dto.py), [GetViewsByRecordTypeErrorBody](workfront/errors/get_views_by_record_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CursorResponseViewDto](workfront/models/cursor_response_view_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetViewsByRecordTypeErrorBody](workfront/errors/get_views_by_record_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_view(id_: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ViewDto, PatchViewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially update a view using PATCH (merge-patch semantics). Only provided fields will be updated; omitted fields remain unchanged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.views.with_raw_response.patch_view(
    "some example string", ViewDto(name="some example string", type_=TypeWorkfrontPlanningApiVersion2ViewsApi.TABLE)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ViewDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchViewErrorBody
```

**Async**

```python
result = await async_client.views.with_raw_response.patch_view(
    "some example string", ViewDto(name="some example string", type_=TypeWorkfrontPlanningApiVersion2ViewsApi.TABLE)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ViewDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchViewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the view to be patched |
| <code>body</code> | <code>[ViewDto](workfront/models/view_dto.py) \| [ViewDtoDict](workfront/models/view_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[ViewDto](workfront/models/view_dto.py), [PatchViewErrorBody](workfront/errors/patch_view_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ViewDto](workfront/models/view_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[PatchViewErrorBody](workfront/errors/patch_view_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_view(id_: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ViewDto, UpdateViewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing view using PUT (full replacement). All fields not provided in the request will be set to null.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.views.with_raw_response.update_view(
    "some example string", ViewDto(name="some example string", type_=TypeWorkfrontPlanningApiVersion2ViewsApi.TABLE)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ViewDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateViewErrorBody
```

**Async**

```python
result = await async_client.views.with_raw_response.update_view(
    "some example string", ViewDto(name="some example string", type_=TypeWorkfrontPlanningApiVersion2ViewsApi.TABLE)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ViewDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateViewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the view to be updated |
| <code>body</code> | <code>[ViewDto](workfront/models/view_dto.py) \| [ViewDtoDict](workfront/models/view_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[ViewDto](workfront/models/view_dto.py), [UpdateViewErrorBody](workfront/errors/update_view_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ViewDto](workfront/models/view_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[UpdateViewErrorBody](workfront/errors/update_view_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Workspaces

> Source: [Workspaces](workfront/apis/workspaces.py)

<details>
<summary><code>def create_workspace(body: WorkspaceBaseDto | WorkspaceBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WorkspaceBaseDto, CreateWorkspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new workspace.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.create_workspace(WorkspaceBaseDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceBaseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkspaceErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.create_workspace(WorkspaceBaseDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceBaseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWorkspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WorkspaceBaseDto](workfront/models/workspace_base_dto.py) \| [WorkspaceBaseDtoDict](workfront/models/workspace_base_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[WorkspaceBaseDto](workfront/models/workspace_base_dto.py), [CreateWorkspaceErrorBody](workfront/errors/create_workspace_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WorkspaceBaseDto](workfront/models/workspace_base_dto.py)</code> -- Created

**On `Failure`**: `error` is <code>[CreateWorkspaceErrorBody](workfront/errors/create_workspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_workspace(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteWorkspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a workspace by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.delete_workspace("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkspaceErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.delete_workspace("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWorkspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the workspace to be deleted |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;None, [DeleteWorkspaceErrorBody](workfront/errors/delete_workspace_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteWorkspaceErrorBody](workfront/errors/delete_workspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v2_workspaces(*, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CursorResponseWorkspaceDto, GetV2WorkspacesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a cursor-paginated list of all workspaces.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.get_v2_workspaces()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseWorkspaceDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2WorkspacesErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.get_v2_workspaces()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CursorResponseWorkspaceDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2WorkspacesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cursor</code> | <code>str \| None</code> | Cursor from the previous page response for fetching the next page<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of items to return per page (1-50, default 20)<br>**Default**: <code>20</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[CursorResponseWorkspaceDto](workfront/models/cursor_response_workspace_dto.py), [GetV2WorkspacesErrorBody](workfront/errors/get_v2_workspaces_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CursorResponseWorkspaceDto](workfront/models/cursor_response_workspace_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetV2WorkspacesErrorBody](workfront/errors/get_v2_workspaces_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_v2_workspaces_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WorkspaceBaseDto, GetV2WorkspacesByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a workspace by its ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.get_v2_workspaces_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceBaseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2WorkspacesByIdErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.get_v2_workspaces_by_id("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceBaseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetV2WorkspacesByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the workspace to be retrieved |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[WorkspaceBaseDto](workfront/models/workspace_base_dto.py), [GetV2WorkspacesByIdErrorBody](workfront/errors/get_v2_workspaces_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WorkspaceBaseDto](workfront/models/workspace_base_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[GetV2WorkspacesByIdErrorBody](workfront/errors/get_v2_workspaces_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 404, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_workspace(id_: str, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WorkspaceDto, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a workspace by its ID along with optional attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.get_workspace("some example string", attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.get_workspace("some example string", attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the workspace to be retrieved |
| <code>attributes</code> | <code>list&#91;str&#93; \| None</code> | List of attributes to be included in the response<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[WorkspaceDto](workfront/models/workspace_dto.py), [RawError](workfront/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[WorkspaceDto](workfront/models/workspace_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](workfront/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_workspaces(*, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WorkspaceListDto, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve a list of all workspaces along with optional attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.get_workspaces(attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.get_workspaces(attributes=["ALL"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceListDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attributes</code> | <code>list&#91;str&#93; \| None</code> | List of attributes to be included in the response<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[WorkspaceListDto](workfront/models/workspace_list_dto.py), [RawError](workfront/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[WorkspaceListDto](workfront/models/workspace_list_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[RawError](workfront/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def patch_workspace(id_: str, body: WorkspaceBaseDto | WorkspaceBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WorkspaceBaseDto, PatchWorkspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Partially update a workspace using PATCH (merge-patch semantics). Only provided fields will be updated; omitted fields remain unchanged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.patch_workspace("some example string", WorkspaceBaseDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceBaseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchWorkspaceErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.patch_workspace("some example string", WorkspaceBaseDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceBaseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PatchWorkspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the workspace to be patched |
| <code>body</code> | <code>[WorkspaceBaseDto](workfront/models/workspace_base_dto.py) \| [WorkspaceBaseDtoDict](workfront/models/workspace_base_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[WorkspaceBaseDto](workfront/models/workspace_base_dto.py), [PatchWorkspaceErrorBody](workfront/errors/patch_workspace_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WorkspaceBaseDto](workfront/models/workspace_base_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[PatchWorkspaceErrorBody](workfront/errors/patch_workspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_workspace(id_: str, body: WorkspaceBaseDto | WorkspaceBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WorkspaceBaseDto, UpdateWorkspaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing workspace using PUT (full replacement). All fields not provided in the request will be set to null.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workspaces.with_raw_response.update_workspace("some example string", WorkspaceBaseDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceBaseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkspaceErrorBody
```

**Async**

```python
result = await async_client.workspaces.with_raw_response.update_workspace("some example string", WorkspaceBaseDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WorkspaceBaseDto
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWorkspaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | ID of the workspace to be updated |
| <code>body</code> | <code>[WorkspaceBaseDto](workfront/models/workspace_base_dto.py) \| [WorkspaceBaseDtoDict](workfront/models/workspace_base_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](workfront/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](workfront/core/results.py)&#91;[WorkspaceBaseDto](workfront/models/workspace_base_dto.py), [UpdateWorkspaceErrorBody](workfront/errors/update_workspace_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WorkspaceBaseDto](workfront/models/workspace_base_dto.py)</code> -- OK

**On `Failure`**: `error` is <code>[UpdateWorkspaceErrorBody](workfront/errors/update_workspace_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 500 | <code>[V2ProblemDetail](workfront/models/v2_problem_detail.py)</code> |
| anything unmapped | <code>[RawError](workfront/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

