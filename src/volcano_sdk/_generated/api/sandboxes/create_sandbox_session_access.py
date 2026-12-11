from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.sandbox_access import SandboxAccess
from ...models.sandbox_access_request import SandboxAccessRequest
from typing import cast
from uuid import UUID



def request_kwargs(
    session_id: UUID | str,
    *,
    body: SandboxAccessRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}






    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sandbox-sessions/{session_id}/access".format(session_id=quote(str(session_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | SandboxAccess:
    if response.status_code == 200:
        response_200 = SandboxAccess.from_dict(response.json())



        return response_200

    response_default = Error.from_dict(response.json())



    return response_default



def build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | SandboxAccess]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    session_id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: SandboxAccessRequest,

) -> Response[Error | SandboxAccess]:
    """ Issue a short-lived port-scoped access credential

     On a managed cloud Builder session, use the registered Builder project's assigned
    `BUILDER_SANDBOX_KEY` or a full-scope project token for that project to issue port-3000 viewport
    access. The URL names the session host. Submit the returned token to /_volcano/access on that host
    from the configured dashboard origin. A renewal form with renew=1 returns HTTP 204. A denied grant
    returns 403. A temporary authorization outage returns 503.

    Args:
        session_id (UUID):
        body (SandboxAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxAccess]
     """


    kwargs = request_kwargs(
        session_id=session_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return build_response(client=client, response=response)

def sync(
    session_id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: SandboxAccessRequest,

) -> Error | SandboxAccess | None:
    """ Issue a short-lived port-scoped access credential

     On a managed cloud Builder session, use the registered Builder project's assigned
    `BUILDER_SANDBOX_KEY` or a full-scope project token for that project to issue port-3000 viewport
    access. The URL names the session host. Submit the returned token to /_volcano/access on that host
    from the configured dashboard origin. A renewal form with renew=1 returns HTTP 204. A denied grant
    returns 403. A temporary authorization outage returns 503.

    Args:
        session_id (UUID):
        body (SandboxAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxAccess
     """


    return sync_detailed(
        session_id=session_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    session_id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: SandboxAccessRequest,

) -> Response[Error | SandboxAccess]:
    """ Issue a short-lived port-scoped access credential

     On a managed cloud Builder session, use the registered Builder project's assigned
    `BUILDER_SANDBOX_KEY` or a full-scope project token for that project to issue port-3000 viewport
    access. The URL names the session host. Submit the returned token to /_volcano/access on that host
    from the configured dashboard origin. A renewal form with renew=1 returns HTTP 204. A denied grant
    returns 403. A temporary authorization outage returns 503.

    Args:
        session_id (UUID):
        body (SandboxAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxAccess]
     """


    kwargs = request_kwargs(
        session_id=session_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return build_response(client=client, response=response)

async def asyncio(
    session_id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: SandboxAccessRequest,

) -> Error | SandboxAccess | None:
    """ Issue a short-lived port-scoped access credential

     On a managed cloud Builder session, use the registered Builder project's assigned
    `BUILDER_SANDBOX_KEY` or a full-scope project token for that project to issue port-3000 viewport
    access. The URL names the session host. Submit the returned token to /_volcano/access on that host
    from the configured dashboard origin. A renewal form with renew=1 returns HTTP 204. A denied grant
    returns 403. A temporary authorization outage returns 503.

    Args:
        session_id (UUID):
        body (SandboxAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxAccess
     """


    return (await asyncio_detailed(
        session_id=session_id,
client=client,
body=body,

    )).parsed
