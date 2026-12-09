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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.add_replication_peer_error import AddReplicationPeerErrorBody, add_replication_peer_error_mapper
from ..errors.describe_domain_replication_error import (
    DescribeDomainReplicationErrorBody,
    describe_domain_replication_error_mapper,
)
from ..errors.failover_replication_error import FailoverReplicationErrorBody, failover_replication_error_mapper
from ..errors.remove_replication_peer_error import RemoveReplicationPeerErrorBody, remove_replication_peer_error_mapper
from ..errors.switchover_replication_error import SwitchoverReplicationErrorBody, switchover_replication_error_mapper
from ..models.add_replication_peer_response import AddReplicationPeerResponse
from ..models.describe_domain_replication_response import DescribeDomainReplicationResponse
from ..models.failover_replication_response import FailoverReplicationResponse
from ..models.opensearch_domain_replication_add_peer202111_request import (
    OpensearchDomainReplicationAddPeer202111Request,
    OpensearchDomainReplicationAddPeer202111RequestDict,
)
from ..models.opensearch_domain_replication_failover202111_request import (
    OpensearchDomainReplicationFailover202111Request,
    OpensearchDomainReplicationFailover202111RequestDict,
)
from ..models.opensearch_domain_replication_remove_peer202111_request import (
    OpensearchDomainReplicationRemovePeer202111Request,
    OpensearchDomainReplicationRemovePeer202111RequestDict,
)
from ..models.opensearch_domain_replication_switchover202111_request import (
    OpensearchDomainReplicationSwitchover202111Request,
    OpensearchDomainReplicationSwitchover202111RequestDict,
)
from ..models.remove_replication_peer_response import RemoveReplicationPeerResponse
from ..models.switchover_replication_response import SwitchoverReplicationResponse
from ..server.server import Server


class Replication:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReplicationWithRawResponse(client, server, auth)

    def add_replication_peer(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationAddPeer202111Request | OpensearchDomainReplicationAddPeer202111RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddReplicationPeerResponse:
        """Starts replicating a domain to a peer domain in another AWS Region. A domain can have one peer. The domain
        you call becomes the primary and the peer becomes the secondary, which receives a copy of the primary's indexes
        and serves read requests. Replication is established asynchronously. Use the DescribeDomainReplication operation
        to check whether the relationship has reached the ACTIVE state.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceAlreadyExistsException; ResourceNotFoundException
                InternalException ValidationException ``error`` is ``ValidationException | DisabledOperationException |
                InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.add_replication_peer(domain_name, body=body, request_options=request_options)
        )

    def describe_domain_replication(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDomainReplicationResponse:
        """Describes the replication arrangement that a domain participates in, including the domain's role and the
        state of its relationship with each peer. A domain that is not replicating is returned with an empty Peers list
        and no Role. Returns ResourceNotFoundException if the domain does not exist.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.describe_domain_replication(domain_name, request_options=request_options))

    def failover_replication(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationFailover202111Request
            | OpensearchDomainReplicationFailover202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FailoverReplicationResponse:
        """Promotes a secondary domain to primary without coordinating with the current primary. Use this operation when
        the primary is unreachable and you cannot wait for it to recover. Writes that had not yet replicated when the
        primary became unreachable are lost. You must set AllowDataLoss to acknowledge this. To promote a domain without
        losing writes, use the SwitchoverReplication operation instead. Call this operation in the Region of the domain
        you want to promote.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.failover_replication(domain_name, body=body, request_options=request_options)
        )

    def remove_replication_peer(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationRemovePeer202111Request
            | OpensearchDomainReplicationRemovePeer202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RemoveReplicationPeerResponse:
        """Stops replicating a domain to its peer. Replication ends for both domains, and each domain keeps the data it
        holds at that point. Neither domain is deleted.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.remove_replication_peer(domain_name, body=body, request_options=request_options)
        )

    def switchover_replication(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationSwitchover202111Request
            | OpensearchDomainReplicationSwitchover202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SwitchoverReplicationResponse:
        """Promotes a secondary domain to primary, coordinating with the current primary so that no writes are lost. Use
        this operation for planned role changes, such as testing your recovery procedure or moving write traffic to
        another Region. Call this operation in the Region of the domain you want to promote. If the current primary is
        unreachable, use the FailoverReplication operation instead.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.switchover_replication(domain_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ReplicationWithRawResponse:
        return self._with_raw_response


class AsyncReplication:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReplicationWithRawResponse(client, server, auth)

    async def add_replication_peer(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationAddPeer202111Request | OpensearchDomainReplicationAddPeer202111RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddReplicationPeerResponse:
        """Starts replicating a domain to a peer domain in another AWS Region. A domain can have one peer. The domain
        you call becomes the primary and the peer becomes the secondary, which receives a copy of the primary's indexes
        and serves read requests. Replication is established asynchronously. Use the DescribeDomainReplication operation
        to check whether the relationship has reached the ACTIVE state.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceAlreadyExistsException; ResourceNotFoundException
                InternalException ValidationException ``error`` is ``ValidationException | DisabledOperationException |
                InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.add_replication_peer(domain_name, body=body, request_options=request_options)
        )

    async def describe_domain_replication(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDomainReplicationResponse:
        """Describes the replication arrangement that a domain participates in, including the domain's role and the
        state of its relationship with each peer. A domain that is not replicating is returned with an empty Peers list
        and no Role. Returns ResourceNotFoundException if the domain does not exist.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_domain_replication(domain_name, request_options=request_options)
        )

    async def failover_replication(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationFailover202111Request
            | OpensearchDomainReplicationFailover202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FailoverReplicationResponse:
        """Promotes a secondary domain to primary without coordinating with the current primary. Use this operation when
        the primary is unreachable and you cannot wait for it to recover. Writes that had not yet replicated when the
        primary became unreachable are lost. You must set AllowDataLoss to acknowledge this. To promote a domain without
        losing writes, use the SwitchoverReplication operation instead. Call this operation in the Region of the domain
        you want to promote.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.failover_replication(domain_name, body=body, request_options=request_options)
        )

    async def remove_replication_peer(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationRemovePeer202111Request
            | OpensearchDomainReplicationRemovePeer202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RemoveReplicationPeerResponse:
        """Stops replicating a domain to its peer. Replication ends for both domains, and each domain keeps the data it
        holds at that point. Neither domain is deleted.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_replication_peer(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def switchover_replication(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationSwitchover202111Request
            | OpensearchDomainReplicationSwitchover202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SwitchoverReplicationResponse:
        """Promotes a secondary domain to primary, coordinating with the current primary so that no writes are lost. Use
        this operation for planned role changes, such as testing your recovery procedure or moving write traffic to
        another Region. Call this operation in the Region of the domain you want to promote. If the current primary is
        unreachable, use the FailoverReplication operation instead.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DisabledOperationException; ResourceNotFoundException InternalException ValidationException
                ``error`` is ``ValidationException | DisabledOperationException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.switchover_replication(
                domain_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncReplicationWithRawResponse:
        return self._with_raw_response


class ReplicationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_replication_peer(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationAddPeer202111Request | OpensearchDomainReplicationAddPeer202111RequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddReplicationPeerResponse, AddReplicationPeerErrorBody]:
        """Starts replicating a domain to a peer domain in another AWS Region. A domain can have one peer. The domain
        you call becomes the primary and the peer becomes the secondary, which receives a copy of the primary's indexes
        and serves read requests. Replication is established asynchronously. Use the DescribeDomainReplication operation
        to check whether the relationship has reached the ACTIVE state.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/replication/addPeer"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainReplicationAddPeer202111Request
                    | OpensearchDomainReplicationAddPeer202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AddReplicationPeerResponse],
            error_mapper=add_replication_peer_error_mapper,
            request_options=request_options,
        )

    def describe_domain_replication(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainReplicationResponse, DescribeDomainReplicationErrorBody]:
        """Describes the replication arrangement that a domain participates in, including the domain's role and the
        state of its relationship with each peer. A domain that is not replicating is returned with an empty Peers list
        and no Role. Returns ResourceNotFoundException if the domain does not exist.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/replication"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainReplicationResponse],
            error_mapper=describe_domain_replication_error_mapper,
            request_options=request_options,
        )

    def failover_replication(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationFailover202111Request
            | OpensearchDomainReplicationFailover202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FailoverReplicationResponse, FailoverReplicationErrorBody]:
        """Promotes a secondary domain to primary without coordinating with the current primary. Use this operation when
        the primary is unreachable and you cannot wait for it to recover. Writes that had not yet replicated when the
        primary became unreachable are lost. You must set AllowDataLoss to acknowledge this. To promote a domain without
        losing writes, use the SwitchoverReplication operation instead. Call this operation in the Region of the domain
        you want to promote.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/replication/failover"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainReplicationFailover202111Request
                    | OpensearchDomainReplicationFailover202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[FailoverReplicationResponse],
            error_mapper=failover_replication_error_mapper,
            request_options=request_options,
        )

    def remove_replication_peer(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationRemovePeer202111Request
            | OpensearchDomainReplicationRemovePeer202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RemoveReplicationPeerResponse, RemoveReplicationPeerErrorBody]:
        """Stops replicating a domain to its peer. Replication ends for both domains, and each domain keeps the data it
        holds at that point. Neither domain is deleted.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/replication/removePeer"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainReplicationRemovePeer202111Request
                    | OpensearchDomainReplicationRemovePeer202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RemoveReplicationPeerResponse],
            error_mapper=remove_replication_peer_error_mapper,
            request_options=request_options,
        )

    def switchover_replication(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationSwitchover202111Request
            | OpensearchDomainReplicationSwitchover202111RequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SwitchoverReplicationResponse, SwitchoverReplicationErrorBody]:
        """Promotes a secondary domain to primary, coordinating with the current primary so that no writes are lost. Use
        this operation for planned role changes, such as testing your recovery procedure or moving write traffic to
        another Region. Call this operation in the Region of the domain you want to promote. If the current primary is
        unreachable, use the FailoverReplication operation instead.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/replication/switchover"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainReplicationSwitchover202111Request
                    | OpensearchDomainReplicationSwitchover202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SwitchoverReplicationResponse],
            error_mapper=switchover_replication_error_mapper,
            request_options=request_options,
        )


class AsyncReplicationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_replication_peer(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationAddPeer202111Request | OpensearchDomainReplicationAddPeer202111RequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddReplicationPeerResponse, AddReplicationPeerErrorBody]:
        """Starts replicating a domain to a peer domain in another AWS Region. A domain can have one peer. The domain
        you call becomes the primary and the peer becomes the secondary, which receives a copy of the primary's indexes
        and serves read requests. Replication is established asynchronously. Use the DescribeDomainReplication operation
        to check whether the relationship has reached the ACTIVE state.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/replication/addPeer"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainReplicationAddPeer202111Request
                    | OpensearchDomainReplicationAddPeer202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AddReplicationPeerResponse],
            error_mapper=add_replication_peer_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_replication(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainReplicationResponse, DescribeDomainReplicationErrorBody]:
        """Describes the replication arrangement that a domain participates in, including the domain's role and the
        state of its relationship with each peer. A domain that is not replicating is returned with an empty Peers list
        and no Role. Returns ResourceNotFoundException if the domain does not exist.

        Args:
            domain_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/replication"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainReplicationResponse],
            error_mapper=describe_domain_replication_error_mapper,
            request_options=request_options,
        )

    async def failover_replication(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationFailover202111Request
            | OpensearchDomainReplicationFailover202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FailoverReplicationResponse, FailoverReplicationErrorBody]:
        """Promotes a secondary domain to primary without coordinating with the current primary. Use this operation when
        the primary is unreachable and you cannot wait for it to recover. Writes that had not yet replicated when the
        primary became unreachable are lost. You must set AllowDataLoss to acknowledge this. To promote a domain without
        losing writes, use the SwitchoverReplication operation instead. Call this operation in the Region of the domain
        you want to promote.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/replication/failover"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainReplicationFailover202111Request
                    | OpensearchDomainReplicationFailover202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[FailoverReplicationResponse],
            error_mapper=failover_replication_error_mapper,
            request_options=request_options,
        )

    async def remove_replication_peer(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationRemovePeer202111Request
            | OpensearchDomainReplicationRemovePeer202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RemoveReplicationPeerResponse, RemoveReplicationPeerErrorBody]:
        """Stops replicating a domain to its peer. Replication ends for both domains, and each domain keeps the data it
        holds at that point. Neither domain is deleted.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/replication/removePeer"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainReplicationRemovePeer202111Request
                    | OpensearchDomainReplicationRemovePeer202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RemoveReplicationPeerResponse],
            error_mapper=remove_replication_peer_error_mapper,
            request_options=request_options,
        )

    async def switchover_replication(
        self,
        domain_name: str,
        *,
        body: (
            OpensearchDomainReplicationSwitchover202111Request
            | OpensearchDomainReplicationSwitchover202111RequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SwitchoverReplicationResponse, SwitchoverReplicationErrorBody]:
        """Promotes a secondary domain to primary, coordinating with the current primary so that no writes are lost. Use
        this operation for planned role changes, such as testing your recovery procedure or moving write traffic to
        another Region. Call this operation in the Region of the domain you want to promote. If the current primary is
        unreachable, use the FailoverReplication operation instead.

        Args:
            domain_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_open_search_service_capability_api(
                "/2021-01-01/opensearch/domain/{DomainName}/replication/switchover"
            ),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    OpensearchDomainReplicationSwitchover202111Request
                    | OpensearchDomainReplicationSwitchover202111RequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SwitchoverReplicationResponse],
            error_mapper=switchover_replication_error_mapper,
            request_options=request_options,
        )
