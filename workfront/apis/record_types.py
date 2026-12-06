from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.create_record_type_error import CreateRecordTypeErrorBody, create_record_type_error_mapper
from ..errors.delete_record_type_error import DeleteRecordTypeErrorBody, delete_record_type_error_mapper
from ..errors.detach_record_type_from_workspace_error import (
    DetachRecordTypeFromWorkspaceErrorBody,
    detach_record_type_from_workspace_error_mapper,
)
from ..errors.get_global_record_types_error import GetGlobalRecordTypesErrorBody, get_global_record_types_error_mapper
from ..errors.get_record_types_by_workspace_error import (
    GetRecordTypesByWorkspaceErrorBody,
    get_record_types_by_workspace_error_mapper,
)
from ..errors.get_v2_record_types_by_id_error import (
    GetV2RecordTypesByIdErrorBody,
    get_v2_record_types_by_id_error_mapper,
)
from ..errors.patch_record_type_error import PatchRecordTypeErrorBody, patch_record_type_error_mapper
from ..errors.update_record_type_error import UpdateRecordTypeErrorBody, update_record_type_error_mapper
from ..models.cursor_response_record_type_dto import CursorResponseRecordTypeDto
from ..models.record_type_base_dto import RecordTypeBaseDto, RecordTypeBaseDtoDict
from ..models.record_type_dto import RecordTypeDto
from ..models.record_type_dto2 import RecordTypeDto2, RecordTypeDto2Dict
from ..server.server import Server


class RecordTypes:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = RecordTypesWithRawResponse(client, server)

    def create_record_type(
        self,
        workspace_id: str,
        body: RecordTypeBaseDto | RecordTypeBaseDtoDict,
        *,
        section_index: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordTypeDto2:
        """Create a new record type in a workspace. Subject to limits: max 100 record types per workspace.

        Args:
            workspace_id: ID of the workspace
            body: The request body.
            section_index: Zero-based index of the section to add the record type to. Defaults to 0 (first section).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (RECORD_TYPE_LIMIT_EXCEEDED) Workspace Not
                Found Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.create_record_type(
                workspace_id, body, section_index=section_index, request_options=request_options
            ),
        )

    def delete_record_type(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a record type and all its associated data, fields, and records. This action is irreversible.

        Args:
            id_: ID of the record type to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden (RECORD_TYPE_IN_HIERARCHY) Not Found Internal Server Error ``error`` is
                ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.delete_record_type(id_, request_options=request_options))

    def detach_record_type_from_workspace(
        self, workspace_id: str, record_type_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Remove a dynamic (global) record type usage from a workspace. The underlying global record type and its data
        are preserved; only the workspace association is removed.

        Args:
            workspace_id: ID of the workspace
            record_type_id: ID of the record type to detach
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            self._with_raw_response.detach_record_type_from_workspace(
                workspace_id, record_type_id, request_options=request_options
            ),
        )

    def get_global_record_types(
        self,
        workspace_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CursorResponseRecordTypeDto:
        """Retrieve a cursor-paginated list of global record types available to attach to a specific workspace.

        Args:
            workspace_id: ID of the workspace
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Workspace Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_global_record_types(
                workspace_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_record_type(
        self, id_: str, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> RecordTypeDto:
        """Retrieve a specific record type by its ID along with optional attributes.

        Args:
            id_: ID of the record type to be retrieved
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_record_type(id_, attributes=attributes, request_options=request_options)
        )

    def get_record_types(
        self,
        workspace_id: str,
        *,
        attributes: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[RecordTypeDto]:
        """Retrieve a list of record types associated with a specified workspace. If a user has view access to
        workspaces, they gain visibility into all record types.

        Args:
            workspace_id: ID of the workspace
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_record_types(
                workspace_id, attributes=attributes, request_options=request_options
            ),
        )

    def get_record_types_by_workspace(
        self,
        workspace_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CursorResponseRecordTypeDto:
        """Retrieve a cursor-paginated list of record types for a specific workspace.

        Args:
            workspace_id: ID of the workspace
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Workspace Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_record_types_by_workspace(
                workspace_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_v2_record_types_by_id(
        self, id_: str, *, scope_workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> RecordTypeDto2:
        """Retrieve a record type by its ID.

        Args:
            id_: ID of the record type to be retrieved
            scope_workspace_id: ID of the workspace to scope dynamic field resolution for global/dynamic record types
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_v2_record_types_by_id(
                id_, scope_workspace_id=scope_workspace_id, request_options=request_options
            ),
        )

    def patch_record_type(
        self,
        id_: str,
        body: RecordTypeDto2 | RecordTypeDto2Dict,
        *,
        scope_workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordTypeDto2:
        """Partially update a record type using PATCH (merge-patch semantics). Only provided fields will be updated;
        omitted fields remain unchanged.

        Args:
            id_: ID of the record type to be patched
            body: The request body.
            scope_workspace_id: For global record types, the workspace whose default-permission rule is set when
                permissionSettings is provided. Defaults to the primary workspace; ignored for regular record types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden Not Found Conflict (write conflict, retry)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.patch_record_type(
                id_, body, scope_workspace_id=scope_workspace_id, request_options=request_options
            ),
        )

    def update_record_type(
        self,
        id_: str,
        body: RecordTypeDto2 | RecordTypeDto2Dict,
        *,
        scope_workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordTypeDto2:
        """Update an existing record type using PUT (full replacement). All fields not provided in the request will be
        set to null.

        Args:
            id_: ID of the record type to be updated
            body: The request body.
            scope_workspace_id: For global record types, the workspace whose default-permission rule is set when
                permissionSettings is provided. Defaults to the primary workspace; ignored for regular record types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (RECORD_TYPE_IN_HIERARCHY) Not Found
                Conflict (write conflict, retry) Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.update_record_type(
                id_, body, scope_workspace_id=scope_workspace_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RecordTypesWithRawResponse:
        return self._with_raw_response


class AsyncRecordTypes:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncRecordTypesWithRawResponse(client, server)

    async def create_record_type(
        self,
        workspace_id: str,
        body: RecordTypeBaseDto | RecordTypeBaseDtoDict,
        *,
        section_index: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordTypeDto2:
        """Create a new record type in a workspace. Subject to limits: max 100 record types per workspace.

        Args:
            workspace_id: ID of the workspace
            body: The request body.
            section_index: Zero-based index of the section to add the record type to. Defaults to 0 (first section).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (RECORD_TYPE_LIMIT_EXCEEDED) Workspace Not
                Found Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.create_record_type(
                workspace_id, body, section_index=section_index, request_options=request_options
            ),
        )

    async def delete_record_type(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Delete a record type and all its associated data, fields, and records. This action is irreversible.

        Args:
            id_: ID of the record type to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden (RECORD_TYPE_IN_HIERARCHY) Not Found Internal Server Error ``error`` is
                ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.delete_record_type(id_, request_options=request_options))

    async def detach_record_type_from_workspace(
        self, workspace_id: str, record_type_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Remove a dynamic (global) record type usage from a workspace. The underlying global record type and its data
        are preserved; only the workspace association is removed.

        Args:
            workspace_id: ID of the workspace
            record_type_id: ID of the record type to detach
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            await self._with_raw_response.detach_record_type_from_workspace(
                workspace_id, record_type_id, request_options=request_options
            ),
        )

    async def get_global_record_types(
        self,
        workspace_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CursorResponseRecordTypeDto:
        """Retrieve a cursor-paginated list of global record types available to attach to a specific workspace.

        Args:
            workspace_id: ID of the workspace
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Workspace Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_global_record_types(
                workspace_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_record_type(
        self, id_: str, *, attributes: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RecordTypeDto:
        """Retrieve a specific record type by its ID along with optional attributes.

        Args:
            id_: ID of the record type to be retrieved
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_record_type(id_, attributes=attributes, request_options=request_options)
        )

    async def get_record_types(
        self,
        workspace_id: str,
        *,
        attributes: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[RecordTypeDto]:
        """Retrieve a list of record types associated with a specified workspace. If a user has view access to
        workspaces, they gain visibility into all record types.

        Args:
            workspace_id: ID of the workspace
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_record_types(
                workspace_id, attributes=attributes, request_options=request_options
            ),
        )

    async def get_record_types_by_workspace(
        self,
        workspace_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CursorResponseRecordTypeDto:
        """Retrieve a cursor-paginated list of record types for a specific workspace.

        Args:
            workspace_id: ID of the workspace
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Workspace Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_record_types_by_workspace(
                workspace_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_v2_record_types_by_id(
        self,
        id_: str,
        *,
        scope_workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordTypeDto2:
        """Retrieve a record type by its ID.

        Args:
            id_: ID of the record type to be retrieved
            scope_workspace_id: ID of the workspace to scope dynamic field resolution for global/dynamic record types
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_v2_record_types_by_id(
                id_, scope_workspace_id=scope_workspace_id, request_options=request_options
            ),
        )

    async def patch_record_type(
        self,
        id_: str,
        body: RecordTypeDto2 | RecordTypeDto2Dict,
        *,
        scope_workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordTypeDto2:
        """Partially update a record type using PATCH (merge-patch semantics). Only provided fields will be updated;
        omitted fields remain unchanged.

        Args:
            id_: ID of the record type to be patched
            body: The request body.
            scope_workspace_id: For global record types, the workspace whose default-permission rule is set when
                permissionSettings is provided. Defaults to the primary workspace; ignored for regular record types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden Not Found Conflict (write conflict, retry)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.patch_record_type(
                id_, body, scope_workspace_id=scope_workspace_id, request_options=request_options
            ),
        )

    async def update_record_type(
        self,
        id_: str,
        body: RecordTypeDto2 | RecordTypeDto2Dict,
        *,
        scope_workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordTypeDto2:
        """Update an existing record type using PUT (full replacement). All fields not provided in the request will be
        set to null.

        Args:
            id_: ID of the record type to be updated
            body: The request body.
            scope_workspace_id: For global record types, the workspace whose default-permission rule is set when
                permissionSettings is provided. Defaults to the primary workspace; ignored for regular record types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (RECORD_TYPE_IN_HIERARCHY) Not Found
                Conflict (write conflict, retry) Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.update_record_type(
                id_, body, scope_workspace_id=scope_workspace_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRecordTypesWithRawResponse:
        return self._with_raw_response


class RecordTypesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def create_record_type(
        self,
        workspace_id: str,
        body: RecordTypeBaseDto | RecordTypeBaseDtoDict,
        *,
        section_index: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordTypeDto2, CreateRecordTypeErrorBody]:
        """Create a new record type in a workspace. Subject to limits: max 100 record types per workspace.

        Args:
            workspace_id: ID of the workspace
            body: The request body.
            section_index: Zero-based index of the section to add the record type to. Defaults to 0 (first section).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/workspaces/{workspaceId}/record-types"),
            path_params=[param[str]("workspaceId", workspace_id)],
            query_params=[param[int | None]("sectionIndex", section_index)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordTypeBaseDto | RecordTypeBaseDtoDict](body),
            decoder=json_decoder[RecordTypeDto2],
            error_mapper=create_record_type_error_mapper,
            request_options=request_options,
        )

    def delete_record_type(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRecordTypeErrorBody]:
        """Delete a record type and all its associated data, fields, and records. This action is irreversible.

        Args:
            id_: ID of the record type to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/record-types/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_record_type_error_mapper,
            request_options=request_options,
        )

    def detach_record_type_from_workspace(
        self, workspace_id: str, record_type_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DetachRecordTypeFromWorkspaceErrorBody]:
        """Remove a dynamic (global) record type usage from a workspace. The underlying global record type and its data
        are preserved; only the workspace association is removed.

        Args:
            workspace_id: ID of the workspace
            record_type_id: ID of the record type to detach
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/workspaces/{workspaceId}/record-types/{recordTypeId}/detach"),
            path_params=[param[str]("workspaceId", workspace_id), param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=detach_record_type_from_workspace_error_mapper,
            request_options=request_options,
        )

    def get_global_record_types(
        self,
        workspace_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseRecordTypeDto, GetGlobalRecordTypesErrorBody]:
        """Retrieve a cursor-paginated list of global record types available to attach to a specific workspace.

        Args:
            workspace_id: ID of the workspace
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/workspaces/{workspaceId}/global-record-types"),
            path_params=[param[str]("workspaceId", workspace_id)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=json_decoder[CursorResponseRecordTypeDto],
            error_mapper=get_global_record_types_error_mapper,
            request_options=request_options,
        )

    def get_record_type(
        self, id_: str, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RecordTypeDto, RawError]:
        """Retrieve a specific record type by its ID along with optional attributes.

        Args:
            id_: ID of the record type to be retrieved
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/record-types/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[list[str] | None]("attributes", attributes)],
            decoder=json_decoder[RecordTypeDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_record_types(
        self,
        workspace_id: str,
        *,
        attributes: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[RecordTypeDto], RawError]:
        """Retrieve a list of record types associated with a specified workspace. If a user has view access to
        workspaces, they gain visibility into all record types.

        Args:
            workspace_id: ID of the workspace
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/record-types"),
            query_params=[param[str]("workspaceId", workspace_id), param[list[str] | None]("attributes", attributes)],
            decoder=json_decoder[list[RecordTypeDto]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_record_types_by_workspace(
        self,
        workspace_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseRecordTypeDto, GetRecordTypesByWorkspaceErrorBody]:
        """Retrieve a cursor-paginated list of record types for a specific workspace.

        Args:
            workspace_id: ID of the workspace
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/workspaces/{workspaceId}/record-types"),
            path_params=[param[str]("workspaceId", workspace_id)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=json_decoder[CursorResponseRecordTypeDto],
            error_mapper=get_record_types_by_workspace_error_mapper,
            request_options=request_options,
        )

    def get_v2_record_types_by_id(
        self, id_: str, *, scope_workspace_id: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RecordTypeDto2, GetV2RecordTypesByIdErrorBody]:
        """Retrieve a record type by its ID.

        Args:
            id_: ID of the record type to be retrieved
            scope_workspace_id: ID of the workspace to scope dynamic field resolution for global/dynamic record types
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/record-types/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("scopeWorkspaceId", scope_workspace_id)],
            decoder=json_decoder[RecordTypeDto2],
            error_mapper=get_v2_record_types_by_id_error_mapper,
            request_options=request_options,
        )

    def patch_record_type(
        self,
        id_: str,
        body: RecordTypeDto2 | RecordTypeDto2Dict,
        *,
        scope_workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordTypeDto2, PatchRecordTypeErrorBody]:
        """Partially update a record type using PATCH (merge-patch semantics). Only provided fields will be updated;
        omitted fields remain unchanged.

        Args:
            id_: ID of the record type to be patched
            body: The request body.
            scope_workspace_id: For global record types, the workspace whose default-permission rule is set when
                permissionSettings is provided. Defaults to the primary workspace; ignored for regular record types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/record-types/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("scopeWorkspaceId", scope_workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordTypeDto2 | RecordTypeDto2Dict](body),
            decoder=json_decoder[RecordTypeDto2],
            error_mapper=patch_record_type_error_mapper,
            request_options=request_options,
        )

    def update_record_type(
        self,
        id_: str,
        body: RecordTypeDto2 | RecordTypeDto2Dict,
        *,
        scope_workspace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordTypeDto2, UpdateRecordTypeErrorBody]:
        """Update an existing record type using PUT (full replacement). All fields not provided in the request will be
        set to null.

        Args:
            id_: ID of the record type to be updated
            body: The request body.
            scope_workspace_id: For global record types, the workspace whose default-permission rule is set when
                permissionSettings is provided. Defaults to the primary workspace; ignored for regular record types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/record-types/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("scopeWorkspaceId", scope_workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordTypeDto2 | RecordTypeDto2Dict](body),
            decoder=json_decoder[RecordTypeDto2],
            error_mapper=update_record_type_error_mapper,
            request_options=request_options,
        )


class AsyncRecordTypesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def create_record_type(
        self,
        workspace_id: str,
        body: RecordTypeBaseDto | RecordTypeBaseDtoDict,
        *,
        section_index: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordTypeDto2, CreateRecordTypeErrorBody]:
        """Create a new record type in a workspace. Subject to limits: max 100 record types per workspace.

        Args:
            workspace_id: ID of the workspace
            body: The request body.
            section_index: Zero-based index of the section to add the record type to. Defaults to 0 (first section).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/workspaces/{workspaceId}/record-types"),
            path_params=[param[str]("workspaceId", workspace_id)],
            query_params=[param[int | None]("sectionIndex", section_index)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordTypeBaseDto | RecordTypeBaseDtoDict](body),
            decoder=async_json_decoder[RecordTypeDto2],
            error_mapper=create_record_type_error_mapper,
            request_options=request_options,
        )

    async def delete_record_type(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRecordTypeErrorBody]:
        """Delete a record type and all its associated data, fields, and records. This action is irreversible.

        Args:
            id_: ID of the record type to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/record-types/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_record_type_error_mapper,
            request_options=request_options,
        )

    async def detach_record_type_from_workspace(
        self, workspace_id: str, record_type_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DetachRecordTypeFromWorkspaceErrorBody]:
        """Remove a dynamic (global) record type usage from a workspace. The underlying global record type and its data
        are preserved; only the workspace association is removed.

        Args:
            workspace_id: ID of the workspace
            record_type_id: ID of the record type to detach
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/workspaces/{workspaceId}/record-types/{recordTypeId}/detach"),
            path_params=[param[str]("workspaceId", workspace_id), param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=detach_record_type_from_workspace_error_mapper,
            request_options=request_options,
        )

    async def get_global_record_types(
        self,
        workspace_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseRecordTypeDto, GetGlobalRecordTypesErrorBody]:
        """Retrieve a cursor-paginated list of global record types available to attach to a specific workspace.

        Args:
            workspace_id: ID of the workspace
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/workspaces/{workspaceId}/global-record-types"),
            path_params=[param[str]("workspaceId", workspace_id)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=async_json_decoder[CursorResponseRecordTypeDto],
            error_mapper=get_global_record_types_error_mapper,
            request_options=request_options,
        )

    async def get_record_type(
        self, id_: str, *, attributes: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RecordTypeDto, RawError]:
        """Retrieve a specific record type by its ID along with optional attributes.

        Args:
            id_: ID of the record type to be retrieved
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/record-types/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[list[str] | None]("attributes", attributes)],
            decoder=async_json_decoder[RecordTypeDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_record_types(
        self,
        workspace_id: str,
        *,
        attributes: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[RecordTypeDto], RawError]:
        """Retrieve a list of record types associated with a specified workspace. If a user has view access to
        workspaces, they gain visibility into all record types.

        Args:
            workspace_id: ID of the workspace
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/record-types"),
            query_params=[param[str]("workspaceId", workspace_id), param[list[str] | None]("attributes", attributes)],
            decoder=async_json_decoder[list[RecordTypeDto]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_record_types_by_workspace(
        self,
        workspace_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseRecordTypeDto, GetRecordTypesByWorkspaceErrorBody]:
        """Retrieve a cursor-paginated list of record types for a specific workspace.

        Args:
            workspace_id: ID of the workspace
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/workspaces/{workspaceId}/record-types"),
            path_params=[param[str]("workspaceId", workspace_id)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=async_json_decoder[CursorResponseRecordTypeDto],
            error_mapper=get_record_types_by_workspace_error_mapper,
            request_options=request_options,
        )

    async def get_v2_record_types_by_id(
        self,
        id_: str,
        *,
        scope_workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordTypeDto2, GetV2RecordTypesByIdErrorBody]:
        """Retrieve a record type by its ID.

        Args:
            id_: ID of the record type to be retrieved
            scope_workspace_id: ID of the workspace to scope dynamic field resolution for global/dynamic record types
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/record-types/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("scopeWorkspaceId", scope_workspace_id)],
            decoder=async_json_decoder[RecordTypeDto2],
            error_mapper=get_v2_record_types_by_id_error_mapper,
            request_options=request_options,
        )

    async def patch_record_type(
        self,
        id_: str,
        body: RecordTypeDto2 | RecordTypeDto2Dict,
        *,
        scope_workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordTypeDto2, PatchRecordTypeErrorBody]:
        """Partially update a record type using PATCH (merge-patch semantics). Only provided fields will be updated;
        omitted fields remain unchanged.

        Args:
            id_: ID of the record type to be patched
            body: The request body.
            scope_workspace_id: For global record types, the workspace whose default-permission rule is set when
                permissionSettings is provided. Defaults to the primary workspace; ignored for regular record types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/record-types/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("scopeWorkspaceId", scope_workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordTypeDto2 | RecordTypeDto2Dict](body),
            decoder=async_json_decoder[RecordTypeDto2],
            error_mapper=patch_record_type_error_mapper,
            request_options=request_options,
        )

    async def update_record_type(
        self,
        id_: str,
        body: RecordTypeDto2 | RecordTypeDto2Dict,
        *,
        scope_workspace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordTypeDto2, UpdateRecordTypeErrorBody]:
        """Update an existing record type using PUT (full replacement). All fields not provided in the request will be
        set to null.

        Args:
            id_: ID of the record type to be updated
            body: The request body.
            scope_workspace_id: For global record types, the workspace whose default-permission rule is set when
                permissionSettings is provided. Defaults to the primary workspace; ignored for regular record types.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/record-types/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("scopeWorkspaceId", scope_workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordTypeDto2 | RecordTypeDto2Dict](body),
            decoder=async_json_decoder[RecordTypeDto2],
            error_mapper=update_record_type_error_mapper,
            request_options=request_options,
        )
