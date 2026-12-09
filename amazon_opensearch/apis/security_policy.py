from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_security_policy_error import CreateSecurityPolicyErrorBody, create_security_policy_error_mapper
from ..errors.delete_security_policy_error import DeleteSecurityPolicyErrorBody, delete_security_policy_error_mapper
from ..errors.get_security_policy_error import GetSecurityPolicyErrorBody, get_security_policy_error_mapper
from ..errors.list_security_policies_error import ListSecurityPoliciesErrorBody, list_security_policies_error_mapper
from ..errors.update_security_policy_error import UpdateSecurityPolicyErrorBody, update_security_policy_error_mapper
from ..models.enums.x_amz_target_amazon_open_search_service_security_policy_api import (
    XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr,
)
from ..models.enums.x_amz_target_delete_security_policy import XAmzTargetDeleteSecurityPolicyOrStr
from ..models.enums.x_amz_target_get_security_policy import XAmzTargetGetSecurityPolicyOrStr
from ..models.enums.x_amz_target_list_security_policies import XAmzTargetListSecurityPoliciesOrStr
from ..models.enums.x_amz_target_update_security_policy import XAmzTargetUpdateSecurityPolicyOrStr
from ..server.server import Server


class SecurityPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecurityPolicyWithRawResponse(client, server, auth)

    def create_security_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a security policy to be used by one or more OpenSearch Serverless collections. Security policies
        provide access to a collection and its OpenSearch Dashboards endpoint from public networks or specific VPC
        endpoints. They also allow you to secure a collection with a KMS encryption key. For more information, see
        Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_security_policy(x_amz_target, request_options=request_options))

    def delete_security_policy(
        self, x_amz_target: XAmzTargetDeleteSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an OpenSearch Serverless security policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.delete_security_policy(x_amz_target, request_options=request_options))

    def get_security_policy(
        self, x_amz_target: XAmzTargetGetSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a configured OpenSearch Serverless security policy. For more information, see
        Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_security_policy(x_amz_target, request_options=request_options))

    def list_security_policies(
        self, x_amz_target: XAmzTargetListSecurityPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about configured OpenSearch Serverless security policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_security_policies(x_amz_target, request_options=request_options))

    def update_security_policy(
        self, x_amz_target: XAmzTargetUpdateSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an OpenSearch Serverless security policy. For more information, see Network access for Amazon
        OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_security_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SecurityPolicyWithRawResponse:
        return self._with_raw_response


class AsyncSecurityPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecurityPolicyWithRawResponse(client, server, auth)

    async def create_security_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a security policy to be used by one or more OpenSearch Serverless collections. Security policies
        provide access to a collection and its OpenSearch Dashboards endpoint from public networks or specific VPC
        endpoints. They also allow you to secure a collection with a KMS encryption key. For more information, see
        Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_security_policy(x_amz_target, request_options=request_options)
        )

    async def delete_security_policy(
        self,
        x_amz_target: XAmzTargetDeleteSecurityPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an OpenSearch Serverless security policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ValidationException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_security_policy(x_amz_target, request_options=request_options)
        )

    async def get_security_policy(
        self,
        x_amz_target: XAmzTargetGetSecurityPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a configured OpenSearch Serverless security policy. For more information, see
        Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_security_policy(x_amz_target, request_options=request_options))

    async def list_security_policies(
        self,
        x_amz_target: XAmzTargetListSecurityPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about configured OpenSearch Serverless security policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_security_policies(x_amz_target, request_options=request_options)
        )

    async def update_security_policy(
        self,
        x_amz_target: XAmzTargetUpdateSecurityPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an OpenSearch Serverless security policy. For more information, see Network access for Amazon
        OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_security_policy(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSecurityPolicyWithRawResponse:
        return self._with_raw_response


class SecurityPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_security_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSecurityPolicyErrorBody]:
        """Creates a security policy to be used by one or more OpenSearch Serverless collections. Security policies
        provide access to a collection and its OpenSearch Dashboards endpoint from public networks or specific VPC
        endpoints. They also allow you to secure a collection with a KMS encryption key. For more information, see
        Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateSecurityPolicy"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_security_policy_error_mapper,
            request_options=request_options,
        )

    def delete_security_policy(
        self, x_amz_target: XAmzTargetDeleteSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteSecurityPolicyErrorBody]:
        """Deletes an OpenSearch Serverless security policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSecurityPolicy"),
            headers=[
                param[XAmzTargetDeleteSecurityPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_security_policy_error_mapper,
            request_options=request_options,
        )

    def get_security_policy(
        self, x_amz_target: XAmzTargetGetSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSecurityPolicyErrorBody]:
        """Returns information about a configured OpenSearch Serverless security policy. For more information, see
        Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSecurityPolicy"),
            headers=[
                param[XAmzTargetGetSecurityPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_security_policy_error_mapper,
            request_options=request_options,
        )

    def list_security_policies(
        self, x_amz_target: XAmzTargetListSecurityPoliciesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSecurityPoliciesErrorBody]:
        """Returns information about configured OpenSearch Serverless security policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSecurityPolicies"),
            headers=[
                param[XAmzTargetListSecurityPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_security_policies_error_mapper,
            request_options=request_options,
        )

    def update_security_policy(
        self, x_amz_target: XAmzTargetUpdateSecurityPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateSecurityPolicyErrorBody]:
        """Updates an OpenSearch Serverless security policy. For more information, see Network access for Amazon
        OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSecurityPolicy"),
            headers=[
                param[XAmzTargetUpdateSecurityPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_security_policy_error_mapper,
            request_options=request_options,
        )


class AsyncSecurityPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_security_policy(
        self,
        x_amz_target: XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateSecurityPolicyErrorBody]:
        """Creates a security policy to be used by one or more OpenSearch Serverless collections. Security policies
        provide access to a collection and its OpenSearch Dashboards endpoint from public networks or specific VPC
        endpoints. They also allow you to secure a collection with a KMS encryption key. For more information, see
        Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateSecurityPolicy"),
            headers=[
                param[XAmzTargetAmazonOpenSearchServiceSecurityPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_security_policy_error_mapper,
            request_options=request_options,
        )

    async def delete_security_policy(
        self,
        x_amz_target: XAmzTargetDeleteSecurityPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSecurityPolicyErrorBody]:
        """Deletes an OpenSearch Serverless security policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSecurityPolicy"),
            headers=[
                param[XAmzTargetDeleteSecurityPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_security_policy_error_mapper,
            request_options=request_options,
        )

    async def get_security_policy(
        self,
        x_amz_target: XAmzTargetGetSecurityPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSecurityPolicyErrorBody]:
        """Returns information about a configured OpenSearch Serverless security policy. For more information, see
        Network access for Amazon OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSecurityPolicy"),
            headers=[
                param[XAmzTargetGetSecurityPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_security_policy_error_mapper,
            request_options=request_options,
        )

    async def list_security_policies(
        self,
        x_amz_target: XAmzTargetListSecurityPoliciesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSecurityPoliciesErrorBody]:
        """Returns information about configured OpenSearch Serverless security policies.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListSecurityPolicies"),
            headers=[
                param[XAmzTargetListSecurityPoliciesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_security_policies_error_mapper,
            request_options=request_options,
        )

    async def update_security_policy(
        self,
        x_amz_target: XAmzTargetUpdateSecurityPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSecurityPolicyErrorBody]:
        """Updates an OpenSearch Serverless security policy. For more information, see Network access for Amazon
        OpenSearch Serverless and Encryption at rest for Amazon OpenSearch Serverless.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateSecurityPolicy"),
            headers=[
                param[XAmzTargetUpdateSecurityPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_security_policy_error_mapper,
            request_options=request_options,
        )
