from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.jira_pairing import JiraPairing
from typing import cast
from uuid import UUID



def request_kwargs(
    pairing_id: UUID | str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/jira/pairings/{pairing_id}".format(pairing_id=quote(str(pairing_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | JiraPairing | None:
    if response.status_code == 200:
        response_200 = JiraPairing.from_dict(response.json())



        return response_200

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
    pairing_id: UUID | str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | JiraPairing]:
    """ Read Jira pairing

     Returns the status of a code issued to the same Volcano sign-in session.

    Args:
        pairing_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | JiraPairing]
     """


    kwargs = request_kwargs(
        pairing_id=pairing_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return build_response(client=client, response=response)

def sync(
    pairing_id: UUID | str,
    *,
    client: AuthenticatedClient,

) -> Error | JiraPairing | None:
    """ Read Jira pairing

     Returns the status of a code issued to the same Volcano sign-in session.

    Args:
        pairing_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | JiraPairing
     """


    return sync_detailed(
        pairing_id=pairing_id,
client=client,

    ).parsed

async def asyncio_detailed(
    pairing_id: UUID | str,
    *,
    client: AuthenticatedClient,

) -> Response[Error | JiraPairing]:
    """ Read Jira pairing

     Returns the status of a code issued to the same Volcano sign-in session.

    Args:
        pairing_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | JiraPairing]
     """


    kwargs = request_kwargs(
        pairing_id=pairing_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return build_response(client=client, response=response)

async def asyncio(
    pairing_id: UUID | str,
    *,
    client: AuthenticatedClient,

) -> Error | JiraPairing | None:
    """ Read Jira pairing

     Returns the status of a code issued to the same Volcano sign-in session.

    Args:
        pairing_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | JiraPairing
     """


    return (await asyncio_detailed(
        pairing_id=pairing_id,
client=client,

    )).parsed
