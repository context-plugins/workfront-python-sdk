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
from ..errors.create_field_error import CreateFieldErrorBody, create_field_error_mapper
from ..errors.delete_field_error import DeleteFieldErrorBody, delete_field_error_mapper
from ..errors.get_field_error import GetFieldErrorBody, get_field_error_mapper
from ..errors.get_fields_by_record_type_error import (
    GetFieldsByRecordTypeErrorBody,
    get_fields_by_record_type_error_mapper,
)
from ..errors.patch_field_error import PatchFieldErrorBody, patch_field_error_mapper
from ..errors.update_field_error import UpdateFieldErrorBody, update_field_error_mapper
from ..models.cursor_response_field_dto import CursorResponseFieldDto
from ..models.field_dto import FieldDto, FieldDtoDict
from ..server.server import Server


class Fields:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = FieldsWithRawResponse(client, server)

    def create_field(
        self, record_type_id: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> FieldDto:
        """Create a new field in a record type. Subject to limits: max 500 fields per record type, max 20 long-text
        fields, max 20 formula fields, max 30 reference fields per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (FIELD_LIMIT_EXCEEDED,
                LONG_TEXT_FIELD_LIMIT_EXCEEDED, FORMULA_FIELD_COUNT_LIMIT_EXCEEDED,
                REFERENCE_FIELDS_COUNT_LIMIT_EXCEEDED, FIELD_DISPLAY_NAME_NOT_UNIQUE) Record Type Not Found Internal
                Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.create_field(record_type_id, body, request_options=request_options))

    def delete_field(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a field by its ID.

        Args:
            id_: ID of the field to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(self._with_raw_response.delete_field(id_, request_options=request_options))

    def get_field(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> FieldDto:
        """Retrieve a field by its ID.

        Args:
            id_: ID of the field to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(self._with_raw_response.get_field(id_, request_options=request_options))

    def get_fields_by_record_type(
        self,
        record_type_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CursorResponseFieldDto:
        """Retrieve a cursor-paginated list of fields for a specific record type.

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
            self._with_raw_response.get_fields_by_record_type(
                record_type_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def patch_field(
        self, id_: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> FieldDto:
        """Partially update a field using PATCH (merge-patch semantics). Only provided fields will be updated; omitted
        fields remain unchanged.

        Args:
            id_: ID of the field to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (FIELD_DISPLAY_NAME_NOT_UNIQUE) Not Found
                Conflict (write conflict, retry) Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.patch_field(id_, body, request_options=request_options))

    def update_field(
        self, id_: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> FieldDto:
        """Update an existing field using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the field to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (FIELD_DISPLAY_NAME_NOT_UNIQUE) Not Found
                Conflict (write conflict, retry) Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.update_field(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> FieldsWithRawResponse:
        return self._with_raw_response


class AsyncFields:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncFieldsWithRawResponse(client, server)

    async def create_field(
        self,
        record_type_id: str,
        body: FieldDto | FieldDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FieldDto:
        """Create a new field in a record type. Subject to limits: max 500 fields per record type, max 20 long-text
        fields, max 20 formula fields, max 30 reference fields per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (FIELD_LIMIT_EXCEEDED,
                LONG_TEXT_FIELD_LIMIT_EXCEEDED, FORMULA_FIELD_COUNT_LIMIT_EXCEEDED,
                REFERENCE_FIELDS_COUNT_LIMIT_EXCEEDED, FIELD_DISPLAY_NAME_NOT_UNIQUE) Record Type Not Found Internal
                Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.create_field(record_type_id, body, request_options=request_options))

    async def delete_field(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Delete a field by its ID.

        Args:
            id_: ID of the field to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_field(id_, request_options=request_options))

    async def get_field(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> FieldDto:
        """Retrieve a field by its ID.

        Args:
            id_: ID of the field to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(await self._with_raw_response.get_field(id_, request_options=request_options))

    async def get_fields_by_record_type(
        self,
        record_type_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CursorResponseFieldDto:
        """Retrieve a cursor-paginated list of fields for a specific record type.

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
            await self._with_raw_response.get_fields_by_record_type(
                record_type_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def patch_field(
        self, id_: str, body: FieldDto | FieldDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FieldDto:
        """Partially update a field using PATCH (merge-patch semantics). Only provided fields will be updated; omitted
        fields remain unchanged.

        Args:
            id_: ID of the field to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (FIELD_DISPLAY_NAME_NOT_UNIQUE) Not Found
                Conflict (write conflict, retry) Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.patch_field(id_, body, request_options=request_options))

    async def update_field(
        self, id_: str, body: FieldDto | FieldDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FieldDto:
        """Update an existing field using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the field to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (FIELD_DISPLAY_NAME_NOT_UNIQUE) Not Found
                Conflict (write conflict, retry) Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.update_field(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFieldsWithRawResponse:
        return self._with_raw_response


class FieldsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def create_field(
        self, record_type_id: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FieldDto, CreateFieldErrorBody]:
        """Create a new field in a record type. Subject to limits: max 500 fields per record type, max 20 long-text
        fields, max 20 formula fields, max 30 reference fields per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/fields"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldDto | FieldDtoDict](body),
            decoder=json_decoder[FieldDto],
            error_mapper=create_field_error_mapper,
            request_options=request_options,
        )

    def delete_field(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFieldErrorBody]:
        """Delete a field by its ID.

        Args:
            id_: ID of the field to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/fields/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_field_error_mapper,
            request_options=request_options,
        )

    def get_field(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FieldDto, GetFieldErrorBody]:
        """Retrieve a field by its ID.

        Args:
            id_: ID of the field to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/fields/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[FieldDto],
            error_mapper=get_field_error_mapper,
            request_options=request_options,
        )

    def get_fields_by_record_type(
        self,
        record_type_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseFieldDto, GetFieldsByRecordTypeErrorBody]:
        """Retrieve a cursor-paginated list of fields for a specific record type.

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
            url_template=self._server.default("/v2/record-types/{recordTypeId}/fields"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=json_decoder[CursorResponseFieldDto],
            error_mapper=get_fields_by_record_type_error_mapper,
            request_options=request_options,
        )

    def patch_field(
        self, id_: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FieldDto, PatchFieldErrorBody]:
        """Partially update a field using PATCH (merge-patch semantics). Only provided fields will be updated; omitted
        fields remain unchanged.

        Args:
            id_: ID of the field to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/fields/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldDto | FieldDtoDict](body),
            decoder=json_decoder[FieldDto],
            error_mapper=patch_field_error_mapper,
            request_options=request_options,
        )

    def update_field(
        self, id_: str, body: FieldDto | FieldDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FieldDto, UpdateFieldErrorBody]:
        """Update an existing field using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the field to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/fields/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldDto | FieldDtoDict](body),
            decoder=json_decoder[FieldDto],
            error_mapper=update_field_error_mapper,
            request_options=request_options,
        )


class AsyncFieldsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def create_field(
        self,
        record_type_id: str,
        body: FieldDto | FieldDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FieldDto, CreateFieldErrorBody]:
        """Create a new field in a record type. Subject to limits: max 500 fields per record type, max 20 long-text
        fields, max 20 formula fields, max 30 reference fields per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/fields"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldDto | FieldDtoDict](body),
            decoder=async_json_decoder[FieldDto],
            error_mapper=create_field_error_mapper,
            request_options=request_options,
        )

    async def delete_field(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFieldErrorBody]:
        """Delete a field by its ID.

        Args:
            id_: ID of the field to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/fields/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_field_error_mapper,
            request_options=request_options,
        )

    async def get_field(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FieldDto, GetFieldErrorBody]:
        """Retrieve a field by its ID.

        Args:
            id_: ID of the field to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/fields/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[FieldDto],
            error_mapper=get_field_error_mapper,
            request_options=request_options,
        )

    async def get_fields_by_record_type(
        self,
        record_type_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseFieldDto, GetFieldsByRecordTypeErrorBody]:
        """Retrieve a cursor-paginated list of fields for a specific record type.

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
            url_template=self._server.default("/v2/record-types/{recordTypeId}/fields"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=async_json_decoder[CursorResponseFieldDto],
            error_mapper=get_fields_by_record_type_error_mapper,
            request_options=request_options,
        )

    async def patch_field(
        self, id_: str, body: FieldDto | FieldDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FieldDto, PatchFieldErrorBody]:
        """Partially update a field using PATCH (merge-patch semantics). Only provided fields will be updated; omitted
        fields remain unchanged.

        Args:
            id_: ID of the field to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/fields/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldDto | FieldDtoDict](body),
            decoder=async_json_decoder[FieldDto],
            error_mapper=patch_field_error_mapper,
            request_options=request_options,
        )

    async def update_field(
        self, id_: str, body: FieldDto | FieldDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FieldDto, UpdateFieldErrorBody]:
        """Update an existing field using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the field to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/fields/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FieldDto | FieldDtoDict](body),
            decoder=async_json_decoder[FieldDto],
            error_mapper=update_field_error_mapper,
            request_options=request_options,
        )
