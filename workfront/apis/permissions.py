from __future__ import annotations

from typing import Any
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
from ..errors.create_access_request_error import CreateAccessRequestErrorBody, create_access_request_error_mapper
from ..errors.delete_access_requests_error import DeleteAccessRequestsErrorBody, delete_access_requests_error_mapper
from ..errors.get_access_requests_error import GetAccessRequestsErrorBody, get_access_requests_error_mapper
from ..errors.get_inheritance_error import GetInheritanceErrorBody, get_inheritance_error_mapper
from ..errors.get_members_error import GetMembersErrorBody, get_members_error_mapper
from ..errors.get_my_permissions_error import GetMyPermissionsErrorBody, get_my_permissions_error_mapper
from ..errors.update_members_error import UpdateMembersErrorBody, update_members_error_mapper
from ..models.access_request_dto import AccessRequestDto
from ..models.create_access_request_dto import CreateAccessRequestDto, CreateAccessRequestDtoDict
from ..models.delete_access_requests_dto import DeleteAccessRequestsDto, DeleteAccessRequestsDtoDict
from ..models.inheritance_dto import InheritanceDto
from ..models.member_permission_dto import MemberPermissionDto
from ..models.permission_dto import PermissionDto
from ..models.update_members_request_dto import UpdateMembersRequestDto, UpdateMembersRequestDtoDict
from ..server.server import Server


class Permissions:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = PermissionsWithRawResponse(client, server)

    def create_access_request(
        self,
        resource_type: str,
        resource_id: str,
        *,
        body: CreateAccessRequestDto | CreateAccessRequestDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates or updates an access request for the current user on the given resource.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_access_request(
                resource_type, resource_id, body=body, request_options=request_options
            ),
        )

    def delete_access_requests(
        self,
        resource_type: str,
        resource_id: str,
        body: DeleteAccessRequestsDto | DeleteAccessRequestsDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Dismisses the specified access requests by ID. Requires MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_access_requests(
                resource_type, resource_id, body, request_options=request_options
            ),
        )

    def get_access_requests(
        self, resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[AccessRequestDto]:
        """Returns all pending access requests for the given resource. Requires MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_access_requests(resource_type, resource_id, request_options=request_options)
        )

    def get_inheritance(
        self, resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> InheritanceDto:
        """Returns whether workspace members inherit their workspace-level access on the record type. Only valid for
        record-types.

        Args:
            resource_type: Type of resource (must be record-types)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_inheritance(resource_type, resource_id, request_options=request_options)
        )

    def get_members(
        self, resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[MemberPermissionDto]:
        """Lists all subjects (users, groups, teams) that have an explicit sharing relation on the resource. Requires
        MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(self._with_raw_response.get_members(resource_type, resource_id, request_options=request_options))

    def get_my_permissions(
        self, resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> PermissionDto:
        """Returns the current user's effective canView, canEdit, canDelete, and canAdd flags for the given resource.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            self._with_raw_response.get_my_permissions(resource_type, resource_id, request_options=request_options)
        )

    def update_members(
        self,
        resource_type: str,
        resource_id: str,
        body: UpdateMembersRequestDto | UpdateMembersRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Grants new roles, changes existing roles, or revokes access for the provided subjects. Requires MANAGE
        permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_members(resource_type, resource_id, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PermissionsWithRawResponse:
        return self._with_raw_response


class AsyncPermissions:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncPermissionsWithRawResponse(client, server)

    async def create_access_request(
        self,
        resource_type: str,
        resource_id: str,
        *,
        body: CreateAccessRequestDto | CreateAccessRequestDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates or updates an access request for the current user on the given resource.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_access_request(
                resource_type, resource_id, body=body, request_options=request_options
            ),
        )

    async def delete_access_requests(
        self,
        resource_type: str,
        resource_id: str,
        body: DeleteAccessRequestsDto | DeleteAccessRequestsDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Dismisses the specified access requests by ID. Requires MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_access_requests(
                resource_type, resource_id, body, request_options=request_options
            ),
        )

    async def get_access_requests(
        self, resource_type: str, resource_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[AccessRequestDto]:
        """Returns all pending access requests for the given resource. Requires MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_access_requests(
                resource_type, resource_id, request_options=request_options
            ),
        )

    async def get_inheritance(
        self, resource_type: str, resource_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> InheritanceDto:
        """Returns whether workspace members inherit their workspace-level access on the record type. Only valid for
        record-types.

        Args:
            resource_type: Type of resource (must be record-types)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_inheritance(resource_type, resource_id, request_options=request_options)
        )

    async def get_members(
        self, resource_type: str, resource_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[MemberPermissionDto]:
        """Lists all subjects (users, groups, teams) that have an explicit sharing relation on the resource. Requires
        MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_members(resource_type, resource_id, request_options=request_options)
        )

    async def get_my_permissions(
        self, resource_type: str, resource_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> PermissionDto:
        """Returns the current user's effective canView, canEdit, canDelete, and canAdd flags for the given resource.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Internal Server Error ``error`` is ``V2ProblemDetail | RawError``."""
        return unwrap(
            await self._with_raw_response.get_my_permissions(
                resource_type, resource_id, request_options=request_options
            ),
        )

    async def update_members(
        self,
        resource_type: str,
        resource_id: str,
        body: UpdateMembersRequestDto | UpdateMembersRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Grants new roles, changes existing roles, or revokes access for the provided subjects. Requires MANAGE
        permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal Server Error ``error`` is ``V2ProblemDetail |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_members(
                resource_type, resource_id, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPermissionsWithRawResponse:
        return self._with_raw_response


class PermissionsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def create_access_request(
        self,
        resource_type: str,
        resource_id: str,
        *,
        body: CreateAccessRequestDto | CreateAccessRequestDtoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateAccessRequestErrorBody]:
        """Creates or updates an access request for the current user on the given resource.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/requests"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateAccessRequestDto | CreateAccessRequestDtoDict | None](body),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_access_request_error_mapper,
            request_options=request_options,
        )

    def delete_access_requests(
        self,
        resource_type: str,
        resource_id: str,
        body: DeleteAccessRequestsDto | DeleteAccessRequestsDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessRequestsErrorBody]:
        """Dismisses the specified access requests by ID. Requires MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/requests"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteAccessRequestsDto | DeleteAccessRequestsDtoDict](body),
            decoder=empty_response,
            error_mapper=delete_access_requests_error_mapper,
            request_options=request_options,
        )

    def get_access_requests(
        self, resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[AccessRequestDto], GetAccessRequestsErrorBody]:
        """Returns all pending access requests for the given resource. Requires MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/requests"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            decoder=json_decoder[list[AccessRequestDto]],
            error_mapper=get_access_requests_error_mapper,
            request_options=request_options,
        )

    def get_inheritance(
        self, resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[InheritanceDto, GetInheritanceErrorBody]:
        """Returns whether workspace members inherit their workspace-level access on the record type. Only valid for
        record-types.

        Args:
            resource_type: Type of resource (must be record-types)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/inheritance"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            decoder=json_decoder[InheritanceDto],
            error_mapper=get_inheritance_error_mapper,
            request_options=request_options,
        )

    def get_members(
        self, resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[MemberPermissionDto], GetMembersErrorBody]:
        """Lists all subjects (users, groups, teams) that have an explicit sharing relation on the resource. Requires
        MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/members"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            decoder=json_decoder[list[MemberPermissionDto]],
            error_mapper=get_members_error_mapper,
            request_options=request_options,
        )

    def get_my_permissions(
        self, resource_type: str, resource_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[PermissionDto, GetMyPermissionsErrorBody]:
        """Returns the current user's effective canView, canEdit, canDelete, and canAdd flags for the given resource.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            decoder=json_decoder[PermissionDto],
            error_mapper=get_my_permissions_error_mapper,
            request_options=request_options,
        )

    def update_members(
        self,
        resource_type: str,
        resource_id: str,
        body: UpdateMembersRequestDto | UpdateMembersRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateMembersErrorBody]:
        """Grants new roles, changes existing roles, or revokes access for the provided subjects. Requires MANAGE
        permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/members"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateMembersRequestDto | UpdateMembersRequestDtoDict](body),
            decoder=empty_response,
            error_mapper=update_members_error_mapper,
            request_options=request_options,
        )


class AsyncPermissionsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def create_access_request(
        self,
        resource_type: str,
        resource_id: str,
        *,
        body: CreateAccessRequestDto | CreateAccessRequestDtoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateAccessRequestErrorBody]:
        """Creates or updates an access request for the current user on the given resource.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/requests"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateAccessRequestDto | CreateAccessRequestDtoDict | None](body),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_access_request_error_mapper,
            request_options=request_options,
        )

    async def delete_access_requests(
        self,
        resource_type: str,
        resource_id: str,
        body: DeleteAccessRequestsDto | DeleteAccessRequestsDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessRequestsErrorBody]:
        """Dismisses the specified access requests by ID. Requires MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/requests"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteAccessRequestsDto | DeleteAccessRequestsDtoDict](body),
            decoder=async_empty_response,
            error_mapper=delete_access_requests_error_mapper,
            request_options=request_options,
        )

    async def get_access_requests(
        self, resource_type: str, resource_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[AccessRequestDto], GetAccessRequestsErrorBody]:
        """Returns all pending access requests for the given resource. Requires MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/requests"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            decoder=async_json_decoder[list[AccessRequestDto]],
            error_mapper=get_access_requests_error_mapper,
            request_options=request_options,
        )

    async def get_inheritance(
        self, resource_type: str, resource_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[InheritanceDto, GetInheritanceErrorBody]:
        """Returns whether workspace members inherit their workspace-level access on the record type. Only valid for
        record-types.

        Args:
            resource_type: Type of resource (must be record-types)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/inheritance"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            decoder=async_json_decoder[InheritanceDto],
            error_mapper=get_inheritance_error_mapper,
            request_options=request_options,
        )

    async def get_members(
        self, resource_type: str, resource_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[MemberPermissionDto], GetMembersErrorBody]:
        """Lists all subjects (users, groups, teams) that have an explicit sharing relation on the resource. Requires
        MANAGE permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/members"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            decoder=async_json_decoder[list[MemberPermissionDto]],
            error_mapper=get_members_error_mapper,
            request_options=request_options,
        )

    async def get_my_permissions(
        self, resource_type: str, resource_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[PermissionDto, GetMyPermissionsErrorBody]:
        """Returns the current user's effective canView, canEdit, canDelete, and canAdd flags for the given resource.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            decoder=async_json_decoder[PermissionDto],
            error_mapper=get_my_permissions_error_mapper,
            request_options=request_options,
        )

    async def update_members(
        self,
        resource_type: str,
        resource_id: str,
        body: UpdateMembersRequestDto | UpdateMembersRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateMembersErrorBody]:
        """Grants new roles, changes existing roles, or revokes access for the provided subjects. Requires MANAGE
        permission.

        Args:
            resource_type: Type of resource (workspaces, record-types, records, views)
            resource_id: ID of the resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v2/permissions/{resourceType}/{resourceId}/members"),
            path_params=[param[str]("resourceType", resource_type), param[str]("resourceId", resource_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateMembersRequestDto | UpdateMembersRequestDtoDict](body),
            decoder=async_empty_response,
            error_mapper=update_members_error_mapper,
            request_options=request_options,
        )
