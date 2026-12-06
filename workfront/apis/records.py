from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncFileInput,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    FileInput,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_empty_response,
    async_json_decoder,
    empty_response,
    file_part,
    json_body,
    json_decoder,
    multipart_body,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.bulk_create_records_error import BulkCreateRecordsErrorBody, bulk_create_records_error_mapper
from ..errors.bulk_delete_records_error import BulkDeleteRecordsErrorBody, bulk_delete_records_error_mapper
from ..errors.bulk_patch_records_error import BulkPatchRecordsErrorBody, bulk_patch_records_error_mapper
from ..errors.bulk_update_records_error import BulkUpdateRecordsErrorBody, bulk_update_records_error_mapper
from ..errors.delete_thumbnail_error import DeleteThumbnailErrorBody, delete_thumbnail_error_mapper
from ..errors.delete_v2_records_by_id_error import DeleteV2RecordsByIdErrorBody, delete_v2_records_by_id_error_mapper
from ..errors.get_history_error import GetHistoryErrorBody, get_history_error_mapper
from ..errors.get_records_by_record_type_error import (
    GetRecordsByRecordTypeErrorBody,
    get_records_by_record_type_error_mapper,
)
from ..errors.get_v2_record_types_by_record_type_id_records_search_error import (
    GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody,
    get_v2_record_types_by_record_type_id_records_search_error_mapper,
)
from ..errors.get_v2_records_by_id_error import GetV2RecordsByIdErrorBody, get_v2_records_by_id_error_mapper
from ..errors.move_records_error import MoveRecordsErrorBody, move_records_error_mapper
from ..errors.patch_record_error import PatchRecordErrorBody, patch_record_error_mapper
from ..errors.post_v2_record_types_by_record_type_id_records_error import (
    PostV2RecordTypesByRecordTypeIdRecordsErrorBody,
    post_v2_record_types_by_record_type_id_records_error_mapper,
)
from ..errors.post_v2_record_types_by_record_type_id_records_search_error import (
    PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody,
    post_v2_record_types_by_record_type_id_records_search_error_mapper,
)
from ..errors.put_v2_records_by_id_error import PutV2RecordsByIdErrorBody, put_v2_records_by_id_error_mapper
from ..errors.upload_thumbnail_error import UploadThumbnailErrorBody, upload_thumbnail_error_mapper
from ..models.bulk_delete_request_dto import BulkDeleteRequestDto, BulkDeleteRequestDtoDict
from ..models.cursor_response_history_entry_dto import CursorResponseHistoryEntryDto
from ..models.grouped_records_dto import GroupedRecordsDto
from ..models.move_records_request_dto import MoveRecordsRequestDto, MoveRecordsRequestDtoDict
from ..models.page_record_dto import PageRecordDto
from ..models.record_base_dto import RecordBaseDto, RecordBaseDtoDict
from ..models.record_bulk_response_dto import RecordBulkResponseDto
from ..models.record_dto import RecordDto, RecordDtoDict
from ..models.record_dto2 import RecordDto2
from ..models.record_search_dto import RecordSearchDto, RecordSearchDtoDict
from ..models.record_search_page_dto import RecordSearchPageDto
from ..models.record_search_request_dto import RecordSearchRequestDto, RecordSearchRequestDtoDict
from ..server.server import Server


class Records:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = RecordsWithRawResponse(client, server)

    def bulk_create_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordBulkResponseDto:
        """Create multiple records in a record type in a single request. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All items created successfully

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Record Type Not Found Internal Server Error ``error`` is
                ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.bulk_create_records(
                record_type_id, body, aliased=aliased, request_options=request_options
            ),
        )

    def bulk_delete_records(
        self,
        record_type_id: str,
        body: BulkDeleteRequestDto | BulkDeleteRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordBulkResponseDto:
        """Delete multiple records by their IDs in a single request. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All items deleted successfully

        Raises:
            ApiError: Bad Request (empty ids list) Unauthorized Forbidden Record Type Not Found Internal Server Error
                ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.bulk_delete_records(record_type_id, body, request_options=request_options)
        )

    def bulk_patch_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordBulkResponseDto:
        """Partially update multiple records using PATCH semantics (merge-patch). Only provided fields are updated;
        omitted fields remain unchanged. Each record must include an id. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All items patched successfully

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Record Type Not Found Conflict (write conflict, retry) Internal
                Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.bulk_patch_records(
                record_type_id, body, aliased=aliased, request_options=request_options
            ),
        )

    def bulk_update_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordBulkResponseDto:
        """Update multiple records using PUT semantics (full replacement). All fields not provided will be set to null.
        Each record must include an id. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All items updated successfully

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Record Type Not Found Conflict (write conflict, retry) Internal
                Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.bulk_update_records(
                record_type_id, body, aliased=aliased, request_options=request_options
            ),
        )

    def create_record(
        self, body: RecordDto | RecordDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> RecordDto:
        """Create a new record with the given details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_record(body, request_options=request_options))

    def delete_record(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a specific record by its ID.

        Args:
            id_: ID of the record to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_record(id_, request_options=request_options))

    def delete_thumbnail(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Remove the record's thumbnail. Idempotent — succeeds with 204 even when no thumbnail is set.

        Args:
            id_: ID of the record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Thumbnail removed

        Raises:
            ApiError: Unauthorized Forbidden Record not found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(self._with_raw_response.delete_thumbnail(id_, request_options=request_options))

    def delete_v2_records_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Delete a record by its ID.

        Args:
            id_: ID of the record to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(self._with_raw_response.delete_v2_records_by_id(id_, request_options=request_options))

    def get_history(
        self,
        id_: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CursorResponseHistoryEntryDto:
        """Retrieve a cursor-paginated list of field change events for a specific record.

        Args:
            id_: ID of the record
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-50, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (invalid cursor or limit) Unauthorized Forbidden Record Not Found Internal Server
                Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.get_history(id_, cursor=cursor, limit=limit, request_options=request_options)
        )

    def get_record(
        self,
        id_: str,
        *,
        aliased: bool | None = None,
        attributes: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordDto:
        """Retrieve a specific record by its ID along with optional attributes.

        Args:
            id_: ID of the record to be retrieved
            aliased: Flag to include alias support
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_record(
                id_, aliased=aliased, attributes=attributes, request_options=request_options
            ),
        )

    def get_records_by_record_type(
        self,
        record_type_id: str,
        *,
        page: int | None = 0,
        size: int | None = 20,
        sort: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PageRecordDto:
        """Retrieve a page-based paginated list of records for a specific record type. Uses standard page/size query
        parameters (default page=0, size=20, sorted by createdAt).

        Args:
            record_type_id: ID of the record type
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Record Type Not Found Internal Server Error ``error`` is ``V2ProblemDetail
                | RawError``."""
        return unwrap(
            self._with_raw_response.get_records_by_record_type(
                record_type_id, page=page, size=size, sort=sort, request_options=request_options
            ),
        )

    def get_v2_record_types_by_record_type_id_records_search(
        self,
        record_type_id: str,
        *,
        record_type_alias: str | None = None,
        aliased: bool | None = False,
        filter_: str | None = None,
        grouping_field_ids: list[str] | None = None,
        scope_workspace_ids: list[str] | None = None,
        global_record_type_workspace_field_id: str | None = None,
        field_ids: list[str] | None = None,
        field_aliases: list[str] | None = None,
        page: int | None = 0,
        size: int | None = 100,
        sort: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordSearchPageDto:
        """Search records using query parameters. Accepts a JSON filter string using the composite filter pattern, field
        projection, and alias-based field access. Returns page-based paginated records along with group information.

        Args:
            record_type_id: ID of the record type
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            filter_: JSON filter using the composite filter pattern. Example:
                {"operator":"AND","conditions":[{"fieldId":"status","condition":"IS","value":"Active"}]}
            grouping_field_ids: List of field IDs to group results by
            scope_workspace_ids: List of workspace IDs to scope the search to (for global record types)
            global_record_type_workspace_field_id: ID of the global record type workspace field (for global record
                types)
            field_ids: List of field IDs to include in the record's data
            field_aliases: List of field aliases to include in the record's data
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (invalid filter parameter) Unauthorized Forbidden Record Type Not Found Internal
                Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.get_v2_record_types_by_record_type_id_records_search(
                record_type_id,
                record_type_alias=record_type_alias,
                aliased=aliased,
                filter_=filter_,
                grouping_field_ids=grouping_field_ids,
                scope_workspace_ids=scope_workspace_ids,
                global_record_type_workspace_field_id=global_record_type_workspace_field_id,
                field_ids=field_ids,
                field_aliases=field_aliases,
                page=page,
                size=size,
                sort=sort,
                request_options=request_options,
            ),
        )

    def get_v2_records_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> RecordDto2:
        """Retrieve a record by its ID.

        Args:
            id_: ID of the record to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(self._with_raw_response.get_v2_records_by_id(id_, request_options=request_options))

    def move_records(
        self,
        record_type_id: str,
        body: MoveRecordsRequestDto | MoveRecordsRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordBulkResponseDto:
        """Reorder one or more records within a record type by specifying where to place them. Provide exactly one of
        putAfterRecordId (place after) or putBeforeRecordId (place before). Maximum 100 records per request. Requires
        EDIT permission on the record type. Move is all-or-nothing: on failure, no records are reordered.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All items moved successfully

        Raises:
            ApiError: Bad Request (invalid move request) Unauthorized Forbidden Record Type or anchor record not found
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.move_records(record_type_id, body, request_options=request_options))

    def patch_record(
        self, id_: str, body: RecordBaseDto | RecordBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> RecordDto2:
        """Partially update an existing record using PATCH (merge-patch semantics). Only provided fields will be
        updated; omitted fields remain unchanged. Setting a field value to JSON null (e.g. {"data":{"F123":null}})
        explicitly clears that field; omitting the key leaves the field untouched. For list-type fields (connections,
        multi-select), you can use operational updates: [{"op": "add", "value": [...]}, {"op": "remove", "value":
        [...]}].

        Args:
            id_: ID of the record to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (RECORD_CONNECTION_LIMIT_EXCEEDED,
                HIERARCHY_RECORD_CONNECTION_LIMIT_EXCEEDED) Not Found Conflict (write conflict, retry) Unprocessable
                Entity (back-reference conflict) Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.patch_record(id_, body, request_options=request_options))

    def post_v2_record_types_by_record_type_id_records(
        self,
        record_type_id: str,
        body: RecordBaseDto | RecordBaseDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordDto2:
        """Create a new record in a record type. Subject to limits: max 25,000 records per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (RECORD_TYPE_RECORD_LIMIT_EXCEEDED) Record
                Type Not Found Unprocessable Entity (back-reference conflict) Internal Server Error ``error`` is
                ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.post_v2_record_types_by_record_type_id_records(
                record_type_id, body, request_options=request_options
            ),
        )

    def post_v2_record_types_by_record_type_id_records_search(
        self,
        record_type_id: str,
        body: RecordSearchRequestDto | RecordSearchRequestDtoDict,
        *,
        aliased: bool | None = False,
        field_ids: list[str] | None = None,
        field_aliases: list[str] | None = None,
        page: int | None = 0,
        size: int | None = 100,
        sort: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RecordSearchPageDto:
        """Search records using the composite filter pattern with strongly-typed conditions. Supports recursive AND/OR
        filter nesting, sorting, grouping, field projection, and alias-based field access. Returns page-based paginated
        records along with group information.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            field_ids: List of field IDs to include in the record's data
            field_aliases: List of field aliases to include in the record's data
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (invalid filter / sort / group) Unauthorized Forbidden Record Type Not Found Internal
                Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.post_v2_record_types_by_record_type_id_records_search(
                record_type_id,
                body,
                aliased=aliased,
                field_ids=field_ids,
                field_aliases=field_aliases,
                page=page,
                size=size,
                sort=sort,
                request_options=request_options,
            ),
        )

    def put_v2_records_by_id(
        self, id_: str, body: RecordBaseDto | RecordBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> RecordDto2:
        """Update an existing record using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the record to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (RECORD_CONNECTION_LIMIT_EXCEEDED,
                HIERARCHY_RECORD_CONNECTION_LIMIT_EXCEEDED) Not Found Conflict (write conflict, retry) Unprocessable
                Entity (back-reference conflict) Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.put_v2_records_by_id(id_, body, request_options=request_options))

    def search_records_get(
        self,
        *,
        record_type_id: str | None = None,
        record_type_alias: str | None = None,
        aliased: bool | None = None,
        filters: str | None = None,
        grouping_field_ids: list[str] | None = None,
        offset: int | None = 0,
        limit: int | None = 500,
        row_order_view_id: str | None = None,
        attributes: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GroupedRecordsDto:
        """Search for records based on specific field values.

        Args:
            record_type_id: Id of the record type
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support
            filters: Filters
            grouping_field_ids: Grouping field ids
            offset: Offset
            limit: Limit
            row_order_view_id: Row order view id
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.search_records_get(
                record_type_id=record_type_id,
                record_type_alias=record_type_alias,
                aliased=aliased,
                filters=filters,
                grouping_field_ids=grouping_field_ids,
                offset=offset,
                limit=limit,
                row_order_view_id=row_order_view_id,
                attributes=attributes,
                request_options=request_options,
            ),
        )

    def search_records_post(
        self,
        body: RecordSearchDto | RecordSearchDtoDict,
        *,
        record_type_alias: str | None = None,
        aliased: bool | None = None,
        attributes: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GroupedRecordsDto:
        """Search for records based on specific field values.

        Args:
            body: The request body.
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.search_records_post(
                body,
                record_type_alias=record_type_alias,
                aliased=aliased,
                attributes=attributes,
                request_options=request_options,
            ),
        )

    def update_record(
        self, id_: str, body: RecordDto | RecordDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> RecordDto:
        """Update an existing record with the given ID and details.

        Args:
            id_: ID of the record to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_record(id_, body, request_options=request_options))

    def upload_thumbnail(
        self, id_: str, file: FileInput, *, request_options: RequestOptionsOrDict | None = None
    ) -> RecordDto2:
        """Replace the record's thumbnail with the uploaded image. Each successful upload produces a new URL, even for
        identical content.

        Args:
            id_: ID of the record
            file: PNG or JPEG image file
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Thumbnail uploaded

        Raises:
            ApiError: Invalid image (THUMBNAIL_EMPTY, THUMBNAIL_INVALID_FORMAT, THUMBNAIL_INVALID_CONTENT,
                THUMBNAIL_SIZE_EXCEEDED) Unauthorized Forbidden Record not found Upload too large (UPLOAD_SIZE_EXCEEDED)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(self._with_raw_response.upload_thumbnail(id_, file, request_options=request_options))

    @property
    def with_raw_response(self) -> RecordsWithRawResponse:
        return self._with_raw_response


class AsyncRecords:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncRecordsWithRawResponse(client, server)

    async def bulk_create_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordBulkResponseDto:
        """Create multiple records in a record type in a single request. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All items created successfully

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Record Type Not Found Internal Server Error ``error`` is
                ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.bulk_create_records(
                record_type_id, body, aliased=aliased, request_options=request_options
            ),
        )

    async def bulk_delete_records(
        self,
        record_type_id: str,
        body: BulkDeleteRequestDto | BulkDeleteRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordBulkResponseDto:
        """Delete multiple records by their IDs in a single request. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All items deleted successfully

        Raises:
            ApiError: Bad Request (empty ids list) Unauthorized Forbidden Record Type Not Found Internal Server Error
                ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.bulk_delete_records(record_type_id, body, request_options=request_options)
        )

    async def bulk_patch_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordBulkResponseDto:
        """Partially update multiple records using PATCH semantics (merge-patch). Only provided fields are updated;
        omitted fields remain unchanged. Each record must include an id. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All items patched successfully

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Record Type Not Found Conflict (write conflict, retry) Internal
                Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.bulk_patch_records(
                record_type_id, body, aliased=aliased, request_options=request_options
            ),
        )

    async def bulk_update_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordBulkResponseDto:
        """Update multiple records using PUT semantics (full replacement). All fields not provided will be set to null.
        Each record must include an id. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All items updated successfully

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Record Type Not Found Conflict (write conflict, retry) Internal
                Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.bulk_update_records(
                record_type_id, body, aliased=aliased, request_options=request_options
            ),
        )

    async def create_record(
        self, body: RecordDto | RecordDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RecordDto:
        """Create a new record with the given details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_record(body, request_options=request_options))

    async def delete_record(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Delete a specific record by its ID.

        Args:
            id_: ID of the record to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_record(id_, request_options=request_options))

    async def delete_thumbnail(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Remove the record's thumbnail. Idempotent — succeeds with 204 even when no thumbnail is set.

        Args:
            id_: ID of the record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Thumbnail removed

        Raises:
            ApiError: Unauthorized Forbidden Record not found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_thumbnail(id_, request_options=request_options))

    async def delete_v2_records_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete a record by its ID.

        Args:
            id_: ID of the record to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_v2_records_by_id(id_, request_options=request_options))

    async def get_history(
        self,
        id_: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CursorResponseHistoryEntryDto:
        """Retrieve a cursor-paginated list of field change events for a specific record.

        Args:
            id_: ID of the record
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-50, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (invalid cursor or limit) Unauthorized Forbidden Record Not Found Internal Server
                Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.get_history(id_, cursor=cursor, limit=limit, request_options=request_options)
        )

    async def get_record(
        self,
        id_: str,
        *,
        aliased: bool | None = None,
        attributes: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordDto:
        """Retrieve a specific record by its ID along with optional attributes.

        Args:
            id_: ID of the record to be retrieved
            aliased: Flag to include alias support
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_record(
                id_, aliased=aliased, attributes=attributes, request_options=request_options
            ),
        )

    async def get_records_by_record_type(
        self,
        record_type_id: str,
        *,
        page: int | None = 0,
        size: int | None = 20,
        sort: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PageRecordDto:
        """Retrieve a page-based paginated list of records for a specific record type. Uses standard page/size query
        parameters (default page=0, size=20, sorted by createdAt).

        Args:
            record_type_id: ID of the record type
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Record Type Not Found Internal Server Error ``error`` is ``V2ProblemDetail
                | RawError``."""
        return unwrap(
            await self._with_raw_response.get_records_by_record_type(
                record_type_id, page=page, size=size, sort=sort, request_options=request_options
            ),
        )

    async def get_v2_record_types_by_record_type_id_records_search(
        self,
        record_type_id: str,
        *,
        record_type_alias: str | None = None,
        aliased: bool | None = False,
        filter_: str | None = None,
        grouping_field_ids: list[str] | None = None,
        scope_workspace_ids: list[str] | None = None,
        global_record_type_workspace_field_id: str | None = None,
        field_ids: list[str] | None = None,
        field_aliases: list[str] | None = None,
        page: int | None = 0,
        size: int | None = 100,
        sort: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordSearchPageDto:
        """Search records using query parameters. Accepts a JSON filter string using the composite filter pattern, field
        projection, and alias-based field access. Returns page-based paginated records along with group information.

        Args:
            record_type_id: ID of the record type
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            filter_: JSON filter using the composite filter pattern. Example:
                {"operator":"AND","conditions":[{"fieldId":"status","condition":"IS","value":"Active"}]}
            grouping_field_ids: List of field IDs to group results by
            scope_workspace_ids: List of workspace IDs to scope the search to (for global record types)
            global_record_type_workspace_field_id: ID of the global record type workspace field (for global record
                types)
            field_ids: List of field IDs to include in the record's data
            field_aliases: List of field aliases to include in the record's data
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (invalid filter parameter) Unauthorized Forbidden Record Type Not Found Internal
                Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v2_record_types_by_record_type_id_records_search(
                record_type_id,
                record_type_alias=record_type_alias,
                aliased=aliased,
                filter_=filter_,
                grouping_field_ids=grouping_field_ids,
                scope_workspace_ids=scope_workspace_ids,
                global_record_type_workspace_field_id=global_record_type_workspace_field_id,
                field_ids=field_ids,
                field_aliases=field_aliases,
                page=page,
                size=size,
                sort=sort,
                request_options=request_options,
            ),
        )

    async def get_v2_records_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RecordDto2:
        """Retrieve a record by its ID.

        Args:
            id_: ID of the record to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden Not Found Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(await self._with_raw_response.get_v2_records_by_id(id_, request_options=request_options))

    async def move_records(
        self,
        record_type_id: str,
        body: MoveRecordsRequestDto | MoveRecordsRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordBulkResponseDto:
        """Reorder one or more records within a record type by specifying where to place them. Provide exactly one of
        putAfterRecordId (place after) or putBeforeRecordId (place before). Maximum 100 records per request. Requires
        EDIT permission on the record type. Move is all-or-nothing: on failure, no records are reordered.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            All items moved successfully

        Raises:
            ApiError: Bad Request (invalid move request) Unauthorized Forbidden Record Type or anchor record not found
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.move_records(record_type_id, body, request_options=request_options))

    async def patch_record(
        self,
        id_: str,
        body: RecordBaseDto | RecordBaseDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordDto2:
        """Partially update an existing record using PATCH (merge-patch semantics). Only provided fields will be
        updated; omitted fields remain unchanged. Setting a field value to JSON null (e.g. {"data":{"F123":null}})
        explicitly clears that field; omitting the key leaves the field untouched. For list-type fields (connections,
        multi-select), you can use operational updates: [{"op": "add", "value": [...]}, {"op": "remove", "value":
        [...]}].

        Args:
            id_: ID of the record to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (RECORD_CONNECTION_LIMIT_EXCEEDED,
                HIERARCHY_RECORD_CONNECTION_LIMIT_EXCEEDED) Not Found Conflict (write conflict, retry) Unprocessable
                Entity (back-reference conflict) Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.patch_record(id_, body, request_options=request_options))

    async def post_v2_record_types_by_record_type_id_records(
        self,
        record_type_id: str,
        body: RecordBaseDto | RecordBaseDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordDto2:
        """Create a new record in a record type. Subject to limits: max 25,000 records per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (RECORD_TYPE_RECORD_LIMIT_EXCEEDED) Record
                Type Not Found Unprocessable Entity (back-reference conflict) Internal Server Error ``error`` is
                ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v2_record_types_by_record_type_id_records(
                record_type_id, body, request_options=request_options
            ),
        )

    async def post_v2_record_types_by_record_type_id_records_search(
        self,
        record_type_id: str,
        body: RecordSearchRequestDto | RecordSearchRequestDtoDict,
        *,
        aliased: bool | None = False,
        field_ids: list[str] | None = None,
        field_aliases: list[str] | None = None,
        page: int | None = 0,
        size: int | None = 100,
        sort: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordSearchPageDto:
        """Search records using the composite filter pattern with strongly-typed conditions. Supports recursive AND/OR
        filter nesting, sorting, grouping, field projection, and alias-based field access. Returns page-based paginated
        records along with group information.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            field_ids: List of field IDs to include in the record's data
            field_aliases: List of field aliases to include in the record's data
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (invalid filter / sort / group) Unauthorized Forbidden Record Type Not Found Internal
                Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.post_v2_record_types_by_record_type_id_records_search(
                record_type_id,
                body,
                aliased=aliased,
                field_ids=field_ids,
                field_aliases=field_aliases,
                page=page,
                size=size,
                sort=sort,
                request_options=request_options,
            ),
        )

    async def put_v2_records_by_id(
        self,
        id_: str,
        body: RecordBaseDto | RecordBaseDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RecordDto2:
        """Update an existing record using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the record to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request (validation failure) Unauthorized Forbidden (RECORD_CONNECTION_LIMIT_EXCEEDED,
                HIERARCHY_RECORD_CONNECTION_LIMIT_EXCEEDED) Not Found Conflict (write conflict, retry) Unprocessable
                Entity (back-reference conflict) Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.put_v2_records_by_id(id_, body, request_options=request_options))

    async def search_records_get(
        self,
        *,
        record_type_id: str | None = None,
        record_type_alias: str | None = None,
        aliased: bool | None = None,
        filters: str | None = None,
        grouping_field_ids: list[str] | None = None,
        offset: int | None = 0,
        limit: int | None = 500,
        row_order_view_id: str | None = None,
        attributes: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GroupedRecordsDto:
        """Search for records based on specific field values.

        Args:
            record_type_id: Id of the record type
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support
            filters: Filters
            grouping_field_ids: Grouping field ids
            offset: Offset
            limit: Limit
            row_order_view_id: Row order view id
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.search_records_get(
                record_type_id=record_type_id,
                record_type_alias=record_type_alias,
                aliased=aliased,
                filters=filters,
                grouping_field_ids=grouping_field_ids,
                offset=offset,
                limit=limit,
                row_order_view_id=row_order_view_id,
                attributes=attributes,
                request_options=request_options,
            ),
        )

    async def search_records_post(
        self,
        body: RecordSearchDto | RecordSearchDtoDict,
        *,
        record_type_alias: str | None = None,
        aliased: bool | None = None,
        attributes: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GroupedRecordsDto:
        """Search for records based on specific field values.

        Args:
            body: The request body.
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.search_records_post(
                body,
                record_type_alias=record_type_alias,
                aliased=aliased,
                attributes=attributes,
                request_options=request_options,
            ),
        )

    async def update_record(
        self, id_: str, body: RecordDto | RecordDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RecordDto:
        """Update an existing record with the given ID and details.

        Args:
            id_: ID of the record to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_record(id_, body, request_options=request_options))

    async def upload_thumbnail(
        self, id_: str, file: AsyncFileInput, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> RecordDto2:
        """Replace the record's thumbnail with the uploaded image. Each successful upload produces a new URL, even for
        identical content.

        Args:
            id_: ID of the record
            file: PNG or JPEG image file
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Thumbnail uploaded

        Raises:
            ApiError: Invalid image (THUMBNAIL_EMPTY, THUMBNAIL_INVALID_FORMAT, THUMBNAIL_INVALID_CONTENT,
                THUMBNAIL_SIZE_EXCEEDED) Unauthorized Forbidden Record not found Upload too large (UPLOAD_SIZE_EXCEEDED)
                Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(await self._with_raw_response.upload_thumbnail(id_, file, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRecordsWithRawResponse:
        return self._with_raw_response


class RecordsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def bulk_create_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordBulkResponseDto, BulkCreateRecordsErrorBody]:
        """Create multiple records in a record type in a single request. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/bulk"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[param[bool | None]("aliased", aliased)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[RecordBaseDto | RecordBaseDtoDict]](body),
            decoder=json_decoder[RecordBulkResponseDto],
            error_mapper=bulk_create_records_error_mapper,
            request_options=request_options,
        )

    def bulk_delete_records(
        self,
        record_type_id: str,
        body: BulkDeleteRequestDto | BulkDeleteRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordBulkResponseDto, BulkDeleteRecordsErrorBody]:
        """Delete multiple records by their IDs in a single request. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/bulk"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BulkDeleteRequestDto | BulkDeleteRequestDtoDict](body),
            decoder=json_decoder[RecordBulkResponseDto],
            error_mapper=bulk_delete_records_error_mapper,
            request_options=request_options,
        )

    def bulk_patch_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordBulkResponseDto, BulkPatchRecordsErrorBody]:
        """Partially update multiple records using PATCH semantics (merge-patch). Only provided fields are updated;
        omitted fields remain unchanged. Each record must include an id. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/bulk"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[param[bool | None]("aliased", aliased)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[RecordBaseDto | RecordBaseDtoDict]](body),
            decoder=json_decoder[RecordBulkResponseDto],
            error_mapper=bulk_patch_records_error_mapper,
            request_options=request_options,
        )

    def bulk_update_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordBulkResponseDto, BulkUpdateRecordsErrorBody]:
        """Update multiple records using PUT semantics (full replacement). All fields not provided will be set to null.
        Each record must include an id. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/bulk"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[param[bool | None]("aliased", aliased)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[RecordBaseDto | RecordBaseDtoDict]](body),
            decoder=json_decoder[RecordBulkResponseDto],
            error_mapper=bulk_update_records_error_mapper,
            request_options=request_options,
        )

    def create_record(
        self, body: RecordDto | RecordDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RecordDto, RawError]:
        """Create a new record with the given details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/records"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordDto | RecordDtoDict](body),
            decoder=json_decoder[RecordDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_record(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Delete a specific record by its ID.

        Args:
            id_: ID of the record to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/records/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_thumbnail(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteThumbnailErrorBody]:
        """Remove the record's thumbnail. Idempotent — succeeds with 204 even when no thumbnail is set.

        Args:
            id_: ID of the record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/records/{id}/thumbnail"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_thumbnail_error_mapper,
            request_options=request_options,
        )

    def delete_v2_records_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteV2RecordsByIdErrorBody]:
        """Delete a record by its ID.

        Args:
            id_: ID of the record to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/records/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=delete_v2_records_by_id_error_mapper,
            request_options=request_options,
        )

    def get_history(
        self,
        id_: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseHistoryEntryDto, GetHistoryErrorBody]:
        """Retrieve a cursor-paginated list of field change events for a specific record.

        Args:
            id_: ID of the record
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-50, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/records/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=json_decoder[CursorResponseHistoryEntryDto],
            error_mapper=get_history_error_mapper,
            request_options=request_options,
        )

    def get_record(
        self,
        id_: str,
        *,
        aliased: bool | None = None,
        attributes: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordDto, RawError]:
        """Retrieve a specific record by its ID along with optional attributes.

        Args:
            id_: ID of the record to be retrieved
            aliased: Flag to include alias support
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/records/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[bool | None]("aliased", aliased), param[list[str] | None]("attributes", attributes)],
            decoder=json_decoder[RecordDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_records_by_record_type(
        self,
        record_type_id: str,
        *,
        page: int | None = 0,
        size: int | None = 20,
        sort: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PageRecordDto, GetRecordsByRecordTypeErrorBody]:
        """Retrieve a page-based paginated list of records for a specific record type. Uses standard page/size query
        parameters (default page=0, size=20, sorted by createdAt).

        Args:
            record_type_id: ID of the record type
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[
                param[int | None]("page", page),
                param[int | None]("size", size),
                param[list[str] | None]("sort", sort),
            ],
            decoder=json_decoder[PageRecordDto],
            error_mapper=get_records_by_record_type_error_mapper,
            request_options=request_options,
        )

    def get_v2_record_types_by_record_type_id_records_search(
        self,
        record_type_id: str,
        *,
        record_type_alias: str | None = None,
        aliased: bool | None = False,
        filter_: str | None = None,
        grouping_field_ids: list[str] | None = None,
        scope_workspace_ids: list[str] | None = None,
        global_record_type_workspace_field_id: str | None = None,
        field_ids: list[str] | None = None,
        field_aliases: list[str] | None = None,
        page: int | None = 0,
        size: int | None = 100,
        sort: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordSearchPageDto, GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody]:
        """Search records using query parameters. Accepts a JSON filter string using the composite filter pattern, field
        projection, and alias-based field access. Returns page-based paginated records along with group information.

        Args:
            record_type_id: ID of the record type
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            filter_: JSON filter using the composite filter pattern. Example:
                {"operator":"AND","conditions":[{"fieldId":"status","condition":"IS","value":"Active"}]}
            grouping_field_ids: List of field IDs to group results by
            scope_workspace_ids: List of workspace IDs to scope the search to (for global record types)
            global_record_type_workspace_field_id: ID of the global record type workspace field (for global record
                types)
            field_ids: List of field IDs to include in the record's data
            field_aliases: List of field aliases to include in the record's data
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/search"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[
                param[str | None]("recordTypeAlias", record_type_alias),
                param[bool | None]("aliased", aliased),
                param[str | None]("filter", filter_),
                param[list[str] | None]("groupingFieldIds", grouping_field_ids),
                param[list[str] | None]("scopeWorkspaceIds", scope_workspace_ids),
                param[str | None]("globalRecordTypeWorkspaceFieldId", global_record_type_workspace_field_id),
                param[list[str] | None]("fieldIds", field_ids),
                param[list[str] | None]("fieldAliases", field_aliases),
                param[int | None]("page", page),
                param[int | None]("size", size),
                param[list[str] | None]("sort", sort),
            ],
            decoder=json_decoder[RecordSearchPageDto],
            error_mapper=get_v2_record_types_by_record_type_id_records_search_error_mapper,
            request_options=request_options,
        )

    def get_v2_records_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RecordDto2, GetV2RecordsByIdErrorBody]:
        """Retrieve a record by its ID.

        Args:
            id_: ID of the record to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/records/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[RecordDto2],
            error_mapper=get_v2_records_by_id_error_mapper,
            request_options=request_options,
        )

    def move_records(
        self,
        record_type_id: str,
        body: MoveRecordsRequestDto | MoveRecordsRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordBulkResponseDto, MoveRecordsErrorBody]:
        """Reorder one or more records within a record type by specifying where to place them. Provide exactly one of
        putAfterRecordId (place after) or putBeforeRecordId (place before). Maximum 100 records per request. Requires
        EDIT permission on the record type. Move is all-or-nothing: on failure, no records are reordered.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/move"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MoveRecordsRequestDto | MoveRecordsRequestDtoDict](body),
            decoder=json_decoder[RecordBulkResponseDto],
            error_mapper=move_records_error_mapper,
            request_options=request_options,
        )

    def patch_record(
        self, id_: str, body: RecordBaseDto | RecordBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RecordDto2, PatchRecordErrorBody]:
        """Partially update an existing record using PATCH (merge-patch semantics). Only provided fields will be
        updated; omitted fields remain unchanged. Setting a field value to JSON null (e.g. {"data":{"F123":null}})
        explicitly clears that field; omitting the key leaves the field untouched. For list-type fields (connections,
        multi-select), you can use operational updates: [{"op": "add", "value": [...]}, {"op": "remove", "value":
        [...]}].

        Args:
            id_: ID of the record to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/records/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordBaseDto | RecordBaseDtoDict](body),
            decoder=json_decoder[RecordDto2],
            error_mapper=patch_record_error_mapper,
            request_options=request_options,
        )

    def post_v2_record_types_by_record_type_id_records(
        self,
        record_type_id: str,
        body: RecordBaseDto | RecordBaseDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordDto2, PostV2RecordTypesByRecordTypeIdRecordsErrorBody]:
        """Create a new record in a record type. Subject to limits: max 25,000 records per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordBaseDto | RecordBaseDtoDict](body),
            decoder=json_decoder[RecordDto2],
            error_mapper=post_v2_record_types_by_record_type_id_records_error_mapper,
            request_options=request_options,
        )

    def post_v2_record_types_by_record_type_id_records_search(
        self,
        record_type_id: str,
        body: RecordSearchRequestDto | RecordSearchRequestDtoDict,
        *,
        aliased: bool | None = False,
        field_ids: list[str] | None = None,
        field_aliases: list[str] | None = None,
        page: int | None = 0,
        size: int | None = 100,
        sort: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordSearchPageDto, PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody]:
        """Search records using the composite filter pattern with strongly-typed conditions. Supports recursive AND/OR
        filter nesting, sorting, grouping, field projection, and alias-based field access. Returns page-based paginated
        records along with group information.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            field_ids: List of field IDs to include in the record's data
            field_aliases: List of field aliases to include in the record's data
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/search"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[
                param[bool | None]("aliased", aliased),
                param[list[str] | None]("fieldIds", field_ids),
                param[list[str] | None]("fieldAliases", field_aliases),
                param[int | None]("page", page),
                param[int | None]("size", size),
                param[list[str] | None]("sort", sort),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordSearchRequestDto | RecordSearchRequestDtoDict](body),
            decoder=json_decoder[RecordSearchPageDto],
            error_mapper=post_v2_record_types_by_record_type_id_records_search_error_mapper,
            request_options=request_options,
        )

    def put_v2_records_by_id(
        self, id_: str, body: RecordBaseDto | RecordBaseDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RecordDto2, PutV2RecordsByIdErrorBody]:
        """Update an existing record using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the record to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/records/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordBaseDto | RecordBaseDtoDict](body),
            decoder=json_decoder[RecordDto2],
            error_mapper=put_v2_records_by_id_error_mapper,
            request_options=request_options,
        )

    def search_records_get(
        self,
        *,
        record_type_id: str | None = None,
        record_type_alias: str | None = None,
        aliased: bool | None = None,
        filters: str | None = None,
        grouping_field_ids: list[str] | None = None,
        offset: int | None = 0,
        limit: int | None = 500,
        row_order_view_id: str | None = None,
        attributes: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupedRecordsDto, RawError]:
        """Search for records based on specific field values.

        Args:
            record_type_id: Id of the record type
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support
            filters: Filters
            grouping_field_ids: Grouping field ids
            offset: Offset
            limit: Limit
            row_order_view_id: Row order view id
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/records/search"),
            query_params=[
                param[str | None]("recordTypeId", record_type_id),
                param[str | None]("recordTypeAlias", record_type_alias),
                param[bool | None]("aliased", aliased),
                param[str | None]("filters", filters),
                param[list[str] | None]("groupingFieldIds", grouping_field_ids),
                param[int | None]("offset", offset),
                param[int | None]("limit", limit),
                param[str | None]("rowOrderViewId", row_order_view_id),
                param[list[str] | None]("attributes", attributes),
            ],
            decoder=json_decoder[GroupedRecordsDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def search_records_post(
        self,
        body: RecordSearchDto | RecordSearchDtoDict,
        *,
        record_type_alias: str | None = None,
        aliased: bool | None = None,
        attributes: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupedRecordsDto, RawError]:
        """Search for records based on specific field values.

        Args:
            body: The request body.
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/records/search"),
            query_params=[
                param[str | None]("recordTypeAlias", record_type_alias),
                param[bool | None]("aliased", aliased),
                param[list[str] | None]("attributes", attributes),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordSearchDto | RecordSearchDtoDict](body),
            decoder=json_decoder[GroupedRecordsDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_record(
        self, id_: str, body: RecordDto | RecordDtoDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RecordDto, RawError]:
        """Update an existing record with the given ID and details.

        Args:
            id_: ID of the record to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/records/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordDto | RecordDtoDict](body),
            decoder=json_decoder[RecordDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def upload_thumbnail(
        self, id_: str, file: FileInput, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[RecordDto2, UploadThumbnailErrorBody]:
        """Replace the record's thumbnail with the uploaded image. Each successful upload produces a new URL, even for
        identical content.

        Args:
            id_: ID of the record
            file: PNG or JPEG image file
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/records/{id}/thumbnail"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(file_part("file", file)),
            decoder=json_decoder[RecordDto2],
            error_mapper=upload_thumbnail_error_mapper,
            request_options=request_options,
        )


class AsyncRecordsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def bulk_create_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordBulkResponseDto, BulkCreateRecordsErrorBody]:
        """Create multiple records in a record type in a single request. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/bulk"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[param[bool | None]("aliased", aliased)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[RecordBaseDto | RecordBaseDtoDict]](body),
            decoder=async_json_decoder[RecordBulkResponseDto],
            error_mapper=bulk_create_records_error_mapper,
            request_options=request_options,
        )

    async def bulk_delete_records(
        self,
        record_type_id: str,
        body: BulkDeleteRequestDto | BulkDeleteRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordBulkResponseDto, BulkDeleteRecordsErrorBody]:
        """Delete multiple records by their IDs in a single request. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/bulk"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BulkDeleteRequestDto | BulkDeleteRequestDtoDict](body),
            decoder=async_json_decoder[RecordBulkResponseDto],
            error_mapper=bulk_delete_records_error_mapper,
            request_options=request_options,
        )

    async def bulk_patch_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordBulkResponseDto, BulkPatchRecordsErrorBody]:
        """Partially update multiple records using PATCH semantics (merge-patch). Only provided fields are updated;
        omitted fields remain unchanged. Each record must include an id. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/bulk"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[param[bool | None]("aliased", aliased)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[RecordBaseDto | RecordBaseDtoDict]](body),
            decoder=async_json_decoder[RecordBulkResponseDto],
            error_mapper=bulk_patch_records_error_mapper,
            request_options=request_options,
        )

    async def bulk_update_records(
        self,
        record_type_id: str,
        body: list[RecordBaseDto | RecordBaseDtoDict],
        *,
        aliased: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordBulkResponseDto, BulkUpdateRecordsErrorBody]:
        """Update multiple records using PUT semantics (full replacement). All fields not provided will be set to null.
        Each record must include an id. Limited to 100 records per request.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/bulk"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[param[bool | None]("aliased", aliased)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[RecordBaseDto | RecordBaseDtoDict]](body),
            decoder=async_json_decoder[RecordBulkResponseDto],
            error_mapper=bulk_update_records_error_mapper,
            request_options=request_options,
        )

    async def create_record(
        self, body: RecordDto | RecordDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RecordDto, RawError]:
        """Create a new record with the given details.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/records"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordDto | RecordDtoDict](body),
            decoder=async_json_decoder[RecordDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_record(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Delete a specific record by its ID.

        Args:
            id_: ID of the record to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/records/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_thumbnail(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteThumbnailErrorBody]:
        """Remove the record's thumbnail. Idempotent — succeeds with 204 even when no thumbnail is set.

        Args:
            id_: ID of the record
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/records/{id}/thumbnail"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_thumbnail_error_mapper,
            request_options=request_options,
        )

    async def delete_v2_records_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteV2RecordsByIdErrorBody]:
        """Delete a record by its ID.

        Args:
            id_: ID of the record to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/records/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=delete_v2_records_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_history(
        self,
        id_: str,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CursorResponseHistoryEntryDto, GetHistoryErrorBody]:
        """Retrieve a cursor-paginated list of field change events for a specific record.

        Args:
            id_: ID of the record
            cursor: Cursor from the previous page response for fetching the next page
            limit: Maximum number of items to return per page (1-50, default 20)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/records/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            decoder=async_json_decoder[CursorResponseHistoryEntryDto],
            error_mapper=get_history_error_mapper,
            request_options=request_options,
        )

    async def get_record(
        self,
        id_: str,
        *,
        aliased: bool | None = None,
        attributes: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordDto, RawError]:
        """Retrieve a specific record by its ID along with optional attributes.

        Args:
            id_: ID of the record to be retrieved
            aliased: Flag to include alias support
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/records/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[bool | None]("aliased", aliased), param[list[str] | None]("attributes", attributes)],
            decoder=async_json_decoder[RecordDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_records_by_record_type(
        self,
        record_type_id: str,
        *,
        page: int | None = 0,
        size: int | None = 20,
        sort: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PageRecordDto, GetRecordsByRecordTypeErrorBody]:
        """Retrieve a page-based paginated list of records for a specific record type. Uses standard page/size query
        parameters (default page=0, size=20, sorted by createdAt).

        Args:
            record_type_id: ID of the record type
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[
                param[int | None]("page", page),
                param[int | None]("size", size),
                param[list[str] | None]("sort", sort),
            ],
            decoder=async_json_decoder[PageRecordDto],
            error_mapper=get_records_by_record_type_error_mapper,
            request_options=request_options,
        )

    async def get_v2_record_types_by_record_type_id_records_search(
        self,
        record_type_id: str,
        *,
        record_type_alias: str | None = None,
        aliased: bool | None = False,
        filter_: str | None = None,
        grouping_field_ids: list[str] | None = None,
        scope_workspace_ids: list[str] | None = None,
        global_record_type_workspace_field_id: str | None = None,
        field_ids: list[str] | None = None,
        field_aliases: list[str] | None = None,
        page: int | None = 0,
        size: int | None = 100,
        sort: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordSearchPageDto, GetV2RecordTypesByRecordTypeIdRecordsSearchErrorBody]:
        """Search records using query parameters. Accepts a JSON filter string using the composite filter pattern, field
        projection, and alias-based field access. Returns page-based paginated records along with group information.

        Args:
            record_type_id: ID of the record type
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            filter_: JSON filter using the composite filter pattern. Example:
                {"operator":"AND","conditions":[{"fieldId":"status","condition":"IS","value":"Active"}]}
            grouping_field_ids: List of field IDs to group results by
            scope_workspace_ids: List of workspace IDs to scope the search to (for global record types)
            global_record_type_workspace_field_id: ID of the global record type workspace field (for global record
                types)
            field_ids: List of field IDs to include in the record's data
            field_aliases: List of field aliases to include in the record's data
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/search"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[
                param[str | None]("recordTypeAlias", record_type_alias),
                param[bool | None]("aliased", aliased),
                param[str | None]("filter", filter_),
                param[list[str] | None]("groupingFieldIds", grouping_field_ids),
                param[list[str] | None]("scopeWorkspaceIds", scope_workspace_ids),
                param[str | None]("globalRecordTypeWorkspaceFieldId", global_record_type_workspace_field_id),
                param[list[str] | None]("fieldIds", field_ids),
                param[list[str] | None]("fieldAliases", field_aliases),
                param[int | None]("page", page),
                param[int | None]("size", size),
                param[list[str] | None]("sort", sort),
            ],
            decoder=async_json_decoder[RecordSearchPageDto],
            error_mapper=get_v2_record_types_by_record_type_id_records_search_error_mapper,
            request_options=request_options,
        )

    async def get_v2_records_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RecordDto2, GetV2RecordsByIdErrorBody]:
        """Retrieve a record by its ID.

        Args:
            id_: ID of the record to be retrieved
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/records/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[RecordDto2],
            error_mapper=get_v2_records_by_id_error_mapper,
            request_options=request_options,
        )

    async def move_records(
        self,
        record_type_id: str,
        body: MoveRecordsRequestDto | MoveRecordsRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordBulkResponseDto, MoveRecordsErrorBody]:
        """Reorder one or more records within a record type by specifying where to place them. Provide exactly one of
        putAfterRecordId (place after) or putBeforeRecordId (place before). Maximum 100 records per request. Requires
        EDIT permission on the record type. Move is all-or-nothing: on failure, no records are reordered.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/move"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MoveRecordsRequestDto | MoveRecordsRequestDtoDict](body),
            decoder=async_json_decoder[RecordBulkResponseDto],
            error_mapper=move_records_error_mapper,
            request_options=request_options,
        )

    async def patch_record(
        self,
        id_: str,
        body: RecordBaseDto | RecordBaseDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordDto2, PatchRecordErrorBody]:
        """Partially update an existing record using PATCH (merge-patch semantics). Only provided fields will be
        updated; omitted fields remain unchanged. Setting a field value to JSON null (e.g. {"data":{"F123":null}})
        explicitly clears that field; omitting the key leaves the field untouched. For list-type fields (connections,
        multi-select), you can use operational updates: [{"op": "add", "value": [...]}, {"op": "remove", "value":
        [...]}].

        Args:
            id_: ID of the record to be patched
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/records/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordBaseDto | RecordBaseDtoDict](body),
            decoder=async_json_decoder[RecordDto2],
            error_mapper=patch_record_error_mapper,
            request_options=request_options,
        )

    async def post_v2_record_types_by_record_type_id_records(
        self,
        record_type_id: str,
        body: RecordBaseDto | RecordBaseDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordDto2, PostV2RecordTypesByRecordTypeIdRecordsErrorBody]:
        """Create a new record in a record type. Subject to limits: max 25,000 records per record type.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordBaseDto | RecordBaseDtoDict](body),
            decoder=async_json_decoder[RecordDto2],
            error_mapper=post_v2_record_types_by_record_type_id_records_error_mapper,
            request_options=request_options,
        )

    async def post_v2_record_types_by_record_type_id_records_search(
        self,
        record_type_id: str,
        body: RecordSearchRequestDto | RecordSearchRequestDtoDict,
        *,
        aliased: bool | None = False,
        field_ids: list[str] | None = None,
        field_aliases: list[str] | None = None,
        page: int | None = 0,
        size: int | None = 100,
        sort: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordSearchPageDto, PostV2RecordTypesByRecordTypeIdRecordsSearchErrorBody]:
        """Search records using the composite filter pattern with strongly-typed conditions. Supports recursive AND/OR
        filter nesting, sorting, grouping, field projection, and alias-based field access. Returns page-based paginated
        records along with group information.

        Args:
            record_type_id: ID of the record type
            body: The request body.
            aliased: Flag to include alias support in response (field keys will be aliases instead of IDs)
            field_ids: List of field IDs to include in the record's data
            field_aliases: List of field aliases to include in the record's data
            page: Zero-based page index (0..N)
            size: The size of the page to be returned
            sort: Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort
                criteria are supported.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/record-types/{recordTypeId}/records/search"),
            path_params=[param[str]("recordTypeId", record_type_id)],
            query_params=[
                param[bool | None]("aliased", aliased),
                param[list[str] | None]("fieldIds", field_ids),
                param[list[str] | None]("fieldAliases", field_aliases),
                param[int | None]("page", page),
                param[int | None]("size", size),
                param[list[str] | None]("sort", sort),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordSearchRequestDto | RecordSearchRequestDtoDict](body),
            decoder=async_json_decoder[RecordSearchPageDto],
            error_mapper=post_v2_record_types_by_record_type_id_records_search_error_mapper,
            request_options=request_options,
        )

    async def put_v2_records_by_id(
        self,
        id_: str,
        body: RecordBaseDto | RecordBaseDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RecordDto2, PutV2RecordsByIdErrorBody]:
        """Update an existing record using PUT (full replacement). All fields not provided in the request will be set to
        null.

        Args:
            id_: ID of the record to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v2/records/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordBaseDto | RecordBaseDtoDict](body),
            decoder=async_json_decoder[RecordDto2],
            error_mapper=put_v2_records_by_id_error_mapper,
            request_options=request_options,
        )

    async def search_records_get(
        self,
        *,
        record_type_id: str | None = None,
        record_type_alias: str | None = None,
        aliased: bool | None = None,
        filters: str | None = None,
        grouping_field_ids: list[str] | None = None,
        offset: int | None = 0,
        limit: int | None = 500,
        row_order_view_id: str | None = None,
        attributes: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupedRecordsDto, RawError]:
        """Search for records based on specific field values.

        Args:
            record_type_id: Id of the record type
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support
            filters: Filters
            grouping_field_ids: Grouping field ids
            offset: Offset
            limit: Limit
            row_order_view_id: Row order view id
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/records/search"),
            query_params=[
                param[str | None]("recordTypeId", record_type_id),
                param[str | None]("recordTypeAlias", record_type_alias),
                param[bool | None]("aliased", aliased),
                param[str | None]("filters", filters),
                param[list[str] | None]("groupingFieldIds", grouping_field_ids),
                param[int | None]("offset", offset),
                param[int | None]("limit", limit),
                param[str | None]("rowOrderViewId", row_order_view_id),
                param[list[str] | None]("attributes", attributes),
            ],
            decoder=async_json_decoder[GroupedRecordsDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def search_records_post(
        self,
        body: RecordSearchDto | RecordSearchDtoDict,
        *,
        record_type_alias: str | None = None,
        aliased: bool | None = None,
        attributes: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GroupedRecordsDto, RawError]:
        """Search for records based on specific field values.

        Args:
            body: The request body.
            record_type_alias: Alias of the record type
            aliased: Flag to include alias support
            attributes: List of attributes to be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/records/search"),
            query_params=[
                param[str | None]("recordTypeAlias", record_type_alias),
                param[bool | None]("aliased", aliased),
                param[list[str] | None]("attributes", attributes),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordSearchDto | RecordSearchDtoDict](body),
            decoder=async_json_decoder[GroupedRecordsDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_record(
        self, id_: str, body: RecordDto | RecordDtoDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RecordDto, RawError]:
        """Update an existing record with the given ID and details.

        Args:
            id_: ID of the record to be updated
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/records/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RecordDto | RecordDtoDict](body),
            decoder=async_json_decoder[RecordDto],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def upload_thumbnail(
        self, id_: str, file: AsyncFileInput, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[RecordDto2, UploadThumbnailErrorBody]:
        """Replace the record's thumbnail with the uploaded image. Each successful upload produces a new URL, even for
        identical content.

        Args:
            id_: ID of the record
            file: PNG or JPEG image file
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/records/{id}/thumbnail"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(file_part("file", file)),
            decoder=async_json_decoder[RecordDto2],
            error_mapper=upload_thumbnail_error_mapper,
            request_options=request_options,
        )
