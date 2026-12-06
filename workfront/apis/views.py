from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_view_error import CreateViewErrorBody, create_view_error_mapper
from ..errors.delete_view_error import DeleteViewErrorBody, delete_view_error_mapper
from ..errors.get_view_error import GetViewErrorBody, get_view_error_mapper
from ..errors.get_views_by_record_type_error import GetViewsByRecordTypeErrorBody, get_views_by_record_type_error_mapper
from ..errors.patch_view_error import PatchViewErrorBody, patch_view_error_mapper
from ..errors.update_view_error import UpdateViewErrorBody, update_view_error_mapper
from ..models.cursor_response_view_dto import CursorResponseViewDto
from ..models.view_dto import ViewDto, ViewDtoDict
from ..server.server import Server


class Views:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ViewsWithRawResponse(client, server)

    def create_view(
        self, record_type_id: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ViewDto:
        """Create a new view for a record type. Subject to limits: max 100 personal views per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (VIEW_LIMIT_EXCEEDED) Record Type Not
                Found Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.create_view(record_type_id, body, request_options=request_options))

    def delete_view(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a view by its ID.

        Args:
            id_: ID of the view to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(self._with_raw_response.delete_view(id_, request_options=request_options))

    def get_view(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ViewDto:
        """Retrieve a view by its ID.

        Args:
            id_: ID of the view to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(self._with_raw_response.get_view(id_, request_options=request_options))

    def get_views_by_record_type(
        self,
        record_type_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CursorResponseViewDto:
        """Retrieve a cursor-paginated list of views for a specific record type.

        Args:
            record_type_id: ID of the record type
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Record Type Not Found Internal Server Error ``error`` is ``V2ProblemDetail
                | RawError``."""
        return unwrap(
            self._with_raw_response.get_views_by_record_type(
                record_type_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def patch_view(
        self, id_: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ViewDto:
        """Partially update a view using PATCH (merge-patch semantics). Only provided fields will be updated; omitted
        fields remain unchanged.

        Args:
            id_: ID of the view to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden Not Found Conflict (write conflict, retry)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.patch_view(id_, body, request_options=request_options))

    def update_view(
        self, id_: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ViewDto:
        """Update an existing view using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the view to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden Not Found Conflict (write conflict, retry)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.update_view(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> ViewsWithRawResponse:
        return self._with_raw_response


class AsyncViews:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncViewsWithRawResponse(client, server)

    async def create_view(
        self,
        record_type_id: str,
        body: ViewDto | ViewDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ViewDto:
        """Create a new view for a record type. Subject to limits: max 100 personal views per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (VIEW_LIMIT_EXCEEDED) Record Type Not
                Found Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.create_view(record_type_id, body, request_options=request_options))

    async def delete_view(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Delete a view by its ID.

        Args:
            id_: ID of the view to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_view(id_, request_options=request_options))

    async def get_view(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> ViewDto:
        """Retrieve a view by its ID.

        Args:
            id_: ID of the view to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(await self._with_raw_response.get_view(id_, request_options=request_options))

    async def get_views_by_record_type(
        self,
        record_type_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CursorResponseViewDto:
        """Retrieve a cursor-paginated list of views for a specific record type.

        Args:
            record_type_id: ID of the record type
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Record Type Not Found Internal Server Error ``error`` is ``V2ProblemDetail
                | RawError``."""
        return unwrap(
            await self._with_raw_response.get_views_by_record_type(
                record_type_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def patch_view(
        self, id_: str, body: ViewDto | ViewDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ViewDto:
        """Partially update a view using PATCH (merge-patch semantics). Only provided fields will be updated; omitted
        fields remain unchanged.

        Args:
            id_: ID of the view to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden Not Found Conflict (write conflict, retry)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.patch_view(id_, body, request_options=request_options))

    async def update_view(
        self, id_: str, body: ViewDto | ViewDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ViewDto:
        """Update an existing view using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the view to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden Not Found Conflict (write conflict, retry)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.update_view(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncViewsWithRawResponse:
        return self._with_raw_response


class ViewsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def create_view(
        self, record_type_id: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ViewDto, CreateViewErrorBody]:
        """Create a new view for a record type. Subject to limits: max 100 personal views per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/views"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewDto | ViewDtoDict](body),
            decoder=json_decoder[ViewDto],
            error_mapper=create_view_error_mapper,
            request_options=request_options,
        )

    def delete_view(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteViewErrorBody]:
        """Delete a view by its ID.

        Args:
            id_: ID of the view to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/views/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_view_error_mapper,
            request_options=request_options,
        )

    def get_view(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ViewDto, GetViewErrorBody]:
        """Retrieve a view by its ID.

        Args:
            id_: ID of the view to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/views/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[ViewDto],
            error_mapper=get_view_error_mapper,
            request_options=request_options,
        )

    def get_views_by_record_type(
        self,
        record_type_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseViewDto, GetViewsByRecordTypeErrorBody]:
        """Retrieve a cursor-paginated list of views for a specific record type.

        Args:
            record_type_id: ID of the record type
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/views"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=json_decoder[CursorResponseViewDto],
            error_mapper=get_views_by_record_type_error_mapper,
            request_options=request_options,
        )

    def patch_view(
        self, id_: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ViewDto, PatchViewErrorBody]:
        """Partially update a view using PATCH (merge-patch semantics). Only provided fields will be updated; omitted
        fields remain unchanged.

        Args:
            id_: ID of the view to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/views/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewDto | ViewDtoDict](body),
            decoder=json_decoder[ViewDto],
            error_mapper=patch_view_error_mapper,
            request_options=request_options,
        )

    def update_view(
        self, id_: str, body: ViewDto | ViewDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ViewDto, UpdateViewErrorBody]:
        """Update an existing view using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the view to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/views/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewDto | ViewDtoDict](body),
            decoder=json_decoder[ViewDto],
            error_mapper=update_view_error_mapper,
            request_options=request_options,
        )


class AsyncViewsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def create_view(
        self,
        record_type_id: str,
        body: ViewDto | ViewDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ViewDto, CreateViewErrorBody]:
        """Create a new view for a record type. Subject to limits: max 100 personal views per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/views"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewDto | ViewDtoDict](body),
            decoder=async_json_decoder[ViewDto],
            error_mapper=create_view_error_mapper,
            request_options=request_options,
        )

    async def delete_view(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteViewErrorBody]:
        """Delete a view by its ID.

        Args:
            id_: ID of the view to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/views/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_view_error_mapper,
            request_options=request_options,
        )

    async def get_view(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ViewDto, GetViewErrorBody]:
        """Retrieve a view by its ID.

        Args:
            id_: ID of the view to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/views/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[ViewDto],
            error_mapper=get_view_error_mapper,
            request_options=request_options,
        )

    async def get_views_by_record_type(
        self,
        record_type_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseViewDto, GetViewsByRecordTypeErrorBody]:
        """Retrieve a cursor-paginated list of views for a specific record type.

        Args:
            record_type_id: ID of the record type
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-100, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/views"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=async_json_decoder[CursorResponseViewDto],
            error_mapper=get_views_by_record_type_error_mapper,
            request_options=request_options,
        )

    async def patch_view(
        self, id_: str, body: ViewDto | ViewDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ViewDto, PatchViewErrorBody]:
        """Partially update a view using PATCH (merge-patch semantics). Only provided fields will be updated; omitted
        fields remain unchanged.

        Args:
            id_: ID of the view to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/views/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewDto | ViewDtoDict](body),
            decoder=async_json_decoder[ViewDto],
            error_mapper=patch_view_error_mapper,
            request_options=request_options,
        )

    async def update_view(
        self, id_: str, body: ViewDto | ViewDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ViewDto, UpdateViewErrorBody]:
        """Update an existing view using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the view to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/views/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewDto | ViewDtoDict](body),
            decoder=async_json_decoder[ViewDto],
            error_mapper=update_view_error_mapper,
            request_options=request_options,
        )
