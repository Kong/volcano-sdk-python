from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.jira_pairing import JiraPairing
from ...models.jira_pairing_create import JiraPairingCreate
from typing import cast



def request_kwargs(
    *,
    body: JiraPairingCreate,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/jira/pairings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | JiraPairing | None:
    if response.status_code == 201:
        response_201 = JiraPairing.from_dict(response.json())



        return response_201

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | JiraPairing]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: JiraPairingCreate,

) -> Response[Error | JiraPairing]:
    """ Start Jira pairing

     Creates a short-lived code for proving a Jira identity or obtaining approval for a Jira project
    binding in the LavaFlow app in Jira.

    Args:
        body (JiraPairingCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | JiraPairing]
     """


    kwargs = request_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    body: JiraPairingCreate,

) -> Error | JiraPairing | None:
    """ Start Jira pairing

     Creates a short-lived code for proving a Jira identity or obtaining approval for a Jira project
    binding in the LavaFlow app in Jira.

    Args:
        body (JiraPairingCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | JiraPairing
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: JiraPairingCreate,

) -> Response[Error | JiraPairing]:
    """ Start Jira pairing

     Creates a short-lived code for proving a Jira identity or obtaining approval for a Jira project
    binding in the LavaFlow app in Jira.

    Args:
        body (JiraPairingCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | JiraPairing]
     """


    kwargs = request_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    body: JiraPairingCreate,

) -> Error | JiraPairing | None:
    """ Start Jira pairing

     Creates a short-lived code for proving a Jira identity or obtaining approval for a Jira project
    binding in the LavaFlow app in Jira.

    Args:
        body (JiraPairingCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | JiraPairing
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
