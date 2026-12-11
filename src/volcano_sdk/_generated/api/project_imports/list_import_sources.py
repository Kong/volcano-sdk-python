from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.import_provider import check_import_provider
from ...models.import_provider import ImportProvider
from ...models.import_sources_response import ImportSourcesResponse
from typing import cast
from uuid import UUID



def request_kwargs(
    provider: ImportProvider,
    *,
    connection_id: UUID | str,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_connection_id = str(connection_id)
    params["connection_id"] = json_connection_id


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/imports/{provider}/sources".format(provider=quote(str(provider), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ImportSourcesResponse | None:
    if response.status_code == 200:
        response_200 = ImportSourcesResponse.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())



        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())



        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())



        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())



        return response_409

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ImportSourcesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: ImportProvider,
    *,
    client: AuthenticatedClient,
    connection_id: UUID | str,

) -> Response[Error | ImportSourcesResponse]:
    """ List project sources available from a provider connection

     Lists provider projects without changing provider or Volcano resources. For `github`, lists every
    repository the GitHub connection reaches through each of its Volcano GitHub App installations, with
    its default branch and whether it is empty.

    Args:
        provider (ImportProvider): Where an import comes from. `vercel` imports a Vercel project
            through a Vercel Integration connection. `github` imports a GitHub repository through the
            caller's own GitHub connection (`GET /user/git/connections`) and one of its Volcano GitHub
            App installations; it has no connect flow of its own under `/user/imports`.
        connection_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImportSourcesResponse]
     """


    kwargs = request_kwargs(
        provider=provider,
connection_id=connection_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return build_response(client=client, response=response)

def sync(
    provider: ImportProvider,
    *,
    client: AuthenticatedClient,
    connection_id: UUID | str,

) -> Error | ImportSourcesResponse | None:
    """ List project sources available from a provider connection

     Lists provider projects without changing provider or Volcano resources. For `github`, lists every
    repository the GitHub connection reaches through each of its Volcano GitHub App installations, with
    its default branch and whether it is empty.

    Args:
        provider (ImportProvider): Where an import comes from. `vercel` imports a Vercel project
            through a Vercel Integration connection. `github` imports a GitHub repository through the
            caller's own GitHub connection (`GET /user/git/connections`) and one of its Volcano GitHub
            App installations; it has no connect flow of its own under `/user/imports`.
        connection_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImportSourcesResponse
     """


    return sync_detailed(
        provider=provider,
client=client,
connection_id=connection_id,

    ).parsed

async def asyncio_detailed(
    provider: ImportProvider,
    *,
    client: AuthenticatedClient,
    connection_id: UUID | str,

) -> Response[Error | ImportSourcesResponse]:
    """ List project sources available from a provider connection

     Lists provider projects without changing provider or Volcano resources. For `github`, lists every
    repository the GitHub connection reaches through each of its Volcano GitHub App installations, with
    its default branch and whether it is empty.

    Args:
        provider (ImportProvider): Where an import comes from. `vercel` imports a Vercel project
            through a Vercel Integration connection. `github` imports a GitHub repository through the
            caller's own GitHub connection (`GET /user/git/connections`) and one of its Volcano GitHub
            App installations; it has no connect flow of its own under `/user/imports`.
        connection_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImportSourcesResponse]
     """


    kwargs = request_kwargs(
        provider=provider,
connection_id=connection_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return build_response(client=client, response=response)

async def asyncio(
    provider: ImportProvider,
    *,
    client: AuthenticatedClient,
    connection_id: UUID | str,

) -> Error | ImportSourcesResponse | None:
    """ List project sources available from a provider connection

     Lists provider projects without changing provider or Volcano resources. For `github`, lists every
    repository the GitHub connection reaches through each of its Volcano GitHub App installations, with
    its default branch and whether it is empty.

    Args:
        provider (ImportProvider): Where an import comes from. `vercel` imports a Vercel project
            through a Vercel Integration connection. `github` imports a GitHub repository through the
            caller's own GitHub connection (`GET /user/git/connections`) and one of its Volcano GitHub
            App installations; it has no connect flow of its own under `/user/imports`.
        connection_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImportSourcesResponse
     """


    return (await asyncio_detailed(
        provider=provider,
client=client,
connection_id=connection_id,

    )).parsed
