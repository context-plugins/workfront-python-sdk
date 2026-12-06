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
from ..errors.create_workspace_error import CreateWorkspaceErrorBody, create_workspace_error_mapper
from ..errors.delete_workspace_error import DeleteWorkspaceErrorBody, delete_workspace_error_mapper
from ..errors.get_v2_workspaces_by_id_error import GetV2WorkspacesByIdErrorBody, get_v2_workspaces_by_id_error_mapper
from ..errors.get_v2_workspaces_error import GetV2WorkspacesErrorBody, get_v2_workspaces_error_mapper
from ..errors.patch_workspace_error import PatchWorkspaceErrorBody, patch_workspace_error_mapper
from ..errors.update_workspace_error import UpdateWorkspaceErrorBody, update_workspace_error_mapper
from ..models.cursor_response_workspace_dto import CursorResponseWorkspaceDto
from ..models.workspace_base_dto import WorkspaceBaseDto, WorkspaceBaseDtoDict
from ..models.workspace_dto import WorkspaceDto
from ..models.workspace_list_dto import WorkspaceListDto
from ..server.server import Server


class Workspaces:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = WorkspacesWithRawResponse(client, server)

    def create_workspace(
        self, body: WorkspaceBaseDto | WorkspaceBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> WorkspaceBaseDto:
        """Create a new workspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (admin only, or WORKSPACE_LIMIT_EXCEEDED)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.create_workspace(body, request_options=request_options))

    def delete_workspace(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a workspace by its ID.

        Args:
            id_: ID of the workspace to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(self._with_raw_response.delete_workspace(id_, request_options=request_options))

    def get_v2_workspaces(
        self, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> CursorResponseWorkspaceDto:
        """Retrieve a cursor-paginated list of all workspaces.

        Args:
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-50, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.get_v2_workspaces(cursor=cursor, limit=limit, request_options=request_options)
        )

    def get_v2_workspaces_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> WorkspaceBaseDto:
        """Retrieve a workspace by its ID.

        Args:
            id_: ID of the workspace to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(self._with_raw_response.get_v2_workspaces_by_id(id_, request_options=request_options))

    def get_workspace(
        self, id_: str, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> WorkspaceDto:
        """Retrieve a workspace by its ID along with optional attributes.

        Args:
            id_: ID of the workspace to be retrieved
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_workspace(id_, attributes=attributes, request_options=request_options)
        )

    def get_workspaces(
        self, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> WorkspaceListDto:
        """Retrieve a list of all workspaces along with optional attributes.

        Args:
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_workspaces(attributes=attributes, request_options=request_options))

    def patch_workspace(
        self,
        id_: str,
        body: WorkspaceBaseDto | WorkspaceBaseDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkspaceBaseDto:
        """Partially update a workspace using PATCH (merge-patch semantics). Only provided fields will be updated;
        omitted fields remain unchanged.

        Args:
            id_: ID of the workspace to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden Not Found Conflict (write conflict, retry)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.patch_workspace(id_, body, request_options=request_options))

    def update_workspace(
        self,
        id_: str,
        body: WorkspaceBaseDto | WorkspaceBaseDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WorkspaceBaseDto:
        """Update an existing workspace using PUT (full replacement). All fields not provided in the request will be set
        to null.

        Args:
            id_: ID of the workspace to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden Not Found Conflict (write conflict, retry)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.update_workspace(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> WorkspacesWithRawResponse:
        return self._with_raw_response


class AsyncWorkspaces:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncWorkspacesWithRawResponse(client, server)

    async def create_workspace(
        self, body: WorkspaceBaseDto | WorkspaceBaseDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WorkspaceBaseDto:
        """Create a new workspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (admin only, or WORKSPACE_LIMIT_EXCEEDED)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.create_workspace(body, request_options=request_options))

    async def delete_workspace(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Delete a workspace by its ID.

        Args:
            id_: ID of the workspace to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_workspace(id_, request_options=request_options))

    async def get_v2_workspaces(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CursorResponseWorkspaceDto:
        """Retrieve a cursor-paginated list of all workspaces.

        Args:
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-50, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v2_workspaces(cursor=cursor, limit=limit, request_options=request_options)
        )

    async def get_v2_workspaces_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WorkspaceBaseDto:
        """Retrieve a workspace by its ID.

        Args:
            id_: ID of the workspace to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(await self._with_raw_response.get_v2_workspaces_by_id(id_, request_options=request_options))

    async def get_workspace(
        self, id_: str, *, attributes: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WorkspaceDto:
        """Retrieve a workspace by its ID along with optional attributes.

        Args:
            id_: ID of the workspace to be retrieved
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_workspace(id_, attributes=attributes, request_options=request_options)
        )

    async def get_workspaces(
        self, *, attributes: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WorkspaceListDto:
        """Retrieve a list of all workspaces along with optional attributes.

        Args:
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_workspaces(attributes=attributes, request_options=request_options)
        )

    async def patch_workspace(
        self,
        id_: str,
        body: WorkspaceBaseDto | WorkspaceBaseDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkspaceBaseDto:
        """Partially update a workspace using PATCH (merge-patch semantics). Only provided fields will be updated;
        omitted fields remain unchanged.

        Args:
            id_: ID of the workspace to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden Not Found Conflict (write conflict, retry)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.patch_workspace(id_, body, request_options=request_options))

    async def update_workspace(
        self,
        id_: str,
        body: WorkspaceBaseDto | WorkspaceBaseDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WorkspaceBaseDto:
        """Update an existing workspace using PUT (full replacement). All fields not provided in the request will be set
        to null.

        Args:
            id_: ID of the workspace to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden Not Found Conflict (write conflict, retry)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.update_workspace(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWorkspacesWithRawResponse:
        return self._with_raw_response


class WorkspacesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def create_workspace(
        self, body: WorkspaceBaseDto | WorkspaceBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspaceBaseDto, CreateWorkspaceErrorBody]:
        """Create a new workspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/workspaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspaceBaseDto | WorkspaceBaseDtoDict](body),
            decoder=json_decoder[WorkspaceBaseDto],
            error_mapper=create_workspace_error_mapper,
            request_options=request_options,
        )

    def delete_workspace(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteWorkspaceErrorBody]:
        """Delete a workspace by its ID.

        Args:
            id_: ID of the workspace to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/workspaces/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_workspace_error_mapper,
            request_options=request_options,
        )

    def get_v2_workspaces(
        self, *, cursor: str | None = None, limit: int | None = 20, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CursorResponseWorkspaceDto, GetV2WorkspacesErrorBody]:
        """Retrieve a cursor-paginated list of all workspaces.

        Args:
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-50, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/workspaces"),
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=json_decoder[CursorResponseWorkspaceDto],
            error_mapper=get_v2_workspaces_error_mapper,
            request_options=request_options,
        )

    def get_v2_workspaces_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspaceBaseDto, GetV2WorkspacesByIdErrorBody]:
        """Retrieve a workspace by its ID.

        Args:
            id_: ID of the workspace to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/workspaces/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[WorkspaceBaseDto],
            error_mapper=get_v2_workspaces_by_id_error_mapper,
            request_options=request_options,
        )

    def get_workspace(
        self, id_: str, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspaceDto, RawError]:
        """Retrieve a workspace by its ID along with optional attributes.

        Args:
            id_: ID of the workspace to be retrieved
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/workspaces/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[list[str] | None]("attributes", attributes)],
            decoder=json_decoder[WorkspaceDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_workspaces(
        self, *, attributes: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspaceListDto, RawError]:
        """Retrieve a list of all workspaces along with optional attributes.

        Args:
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/workspaces"),
            query_params=[param[list[str] | None]("attributes", attributes)],
            decoder=json_decoder[WorkspaceListDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def patch_workspace(
        self,
        id_: str,
        body: WorkspaceBaseDto | WorkspaceBaseDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspaceBaseDto, PatchWorkspaceErrorBody]:
        """Partially update a workspace using PATCH (merge-patch semantics). Only provided fields will be updated;
        omitted fields remain unchanged.

        Args:
            id_: ID of the workspace to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/workspaces/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspaceBaseDto | WorkspaceBaseDtoDict](body),
            decoder=json_decoder[WorkspaceBaseDto],
            error_mapper=patch_workspace_error_mapper,
            request_options=request_options,
        )

    def update_workspace(
        self,
        id_: str,
        body: WorkspaceBaseDto | WorkspaceBaseDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspaceBaseDto, UpdateWorkspaceErrorBody]:
        """Update an existing workspace using PUT (full replacement). All fields not provided in the request will be set
        to null.

        Args:
            id_: ID of the workspace to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/workspaces/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspaceBaseDto | WorkspaceBaseDtoDict](body),
            decoder=json_decoder[WorkspaceBaseDto],
            error_mapper=update_workspace_error_mapper,
            request_options=request_options,
        )


class AsyncWorkspacesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def create_workspace(
        self, body: WorkspaceBaseDto | WorkspaceBaseDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspaceBaseDto, CreateWorkspaceErrorBody]:
        """Create a new workspace.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/workspaces"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspaceBaseDto | WorkspaceBaseDtoDict](body),
            decoder=async_json_decoder[WorkspaceBaseDto],
            error_mapper=create_workspace_error_mapper,
            request_options=request_options,
        )

    async def delete_workspace(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteWorkspaceErrorBody]:
        """Delete a workspace by its ID.

        Args:
            id_: ID of the workspace to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/workspaces/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_workspace_error_mapper,
            request_options=request_options,
        )

    async def get_v2_workspaces(
        self,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseWorkspaceDto, GetV2WorkspacesErrorBody]:
        """Retrieve a cursor-paginated list of all workspaces.

        Args:
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-50, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/workspaces"),
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=async_json_decoder[CursorResponseWorkspaceDto],
            error_mapper=get_v2_workspaces_error_mapper,
            request_options=request_options,
        )

    async def get_v2_workspaces_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspaceBaseDto, GetV2WorkspacesByIdErrorBody]:
        """Retrieve a workspace by its ID.

        Args:
            id_: ID of the workspace to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/workspaces/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[WorkspaceBaseDto],
            error_mapper=get_v2_workspaces_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_workspace(
        self, id_: str, *, attributes: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspaceDto, RawError]:
        """Retrieve a workspace by its ID along with optional attributes.

        Args:
            id_: ID of the workspace to be retrieved
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/workspaces/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[list[str] | None]("attributes", attributes)],
            decoder=async_json_decoder[WorkspaceDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_workspaces(
        self, *, attributes: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WorkspaceListDto, RawError]:
        """Retrieve a list of all workspaces along with optional attributes.

        Args:
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/workspaces"),
            query_params=[param[list[str] | None]("attributes", attributes)],
            decoder=async_json_decoder[WorkspaceListDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def patch_workspace(
        self,
        id_: str,
        body: WorkspaceBaseDto | WorkspaceBaseDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspaceBaseDto, PatchWorkspaceErrorBody]:
        """Partially update a workspace using PATCH (merge-patch semantics). Only provided fields will be updated;
        omitted fields remain unchanged.

        Args:
            id_: ID of the workspace to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/workspaces/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspaceBaseDto | WorkspaceBaseDtoDict](body),
            decoder=async_json_decoder[WorkspaceBaseDto],
            error_mapper=patch_workspace_error_mapper,
            request_options=request_options,
        )

    async def update_workspace(
        self,
        id_: str,
        body: WorkspaceBaseDto | WorkspaceBaseDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WorkspaceBaseDto, UpdateWorkspaceErrorBody]:
        """Update an existing workspace using PUT (full replacement). All fields not provided in the request will be set
        to null.

        Args:
            id_: ID of the workspace to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/workspaces/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspaceBaseDto | WorkspaceBaseDtoDict](body),
            decoder=async_json_decoder[WorkspaceBaseDto],
            error_mapper=update_workspace_error_mapper,
            request_options=request_options,
        )
