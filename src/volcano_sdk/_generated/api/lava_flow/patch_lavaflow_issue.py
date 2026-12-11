from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.patch_lavaflow_issue_body import PatchLavaflowIssueBody
from typing import cast
from uuid import UUID



def request_kwargs(
    issue_id: UUID | str,
    *,
    body: PatchLavaflowIssueBody,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/lavaflow/issues/{issue_id}".format(issue_id=quote(str(issue_id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    issue_id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: PatchLavaflowIssueBody,

) -> Response[Any | Error]:
    """ Archive or restore a LavaFlow issue

     Changes only board visibility. Set archived to true to move an eligible
    issue to board history or false to restore a manually archived issue.
    An active run or an open pull request prevents archiving. The issue and
    its runs remain readable. The project owner must be signed in.

    Args:
        issue_id (UUID):
        body (PatchLavaflowIssueBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = request_kwargs(
        issue_id=issue_id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return build_response(client=client, response=response)

def sync(
    issue_id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: PatchLavaflowIssueBody,

) -> Any | Error | None:
    """ Archive or restore a LavaFlow issue

     Changes only board visibility. Set archived to true to move an eligible
    issue to board history or false to restore a manually archived issue.
    An active run or an open pull request prevents archiving. The issue and
    its runs remain readable. The project owner must be signed in.

    Args:
        issue_id (UUID):
        body (PatchLavaflowIssueBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return sync_detailed(
        issue_id=issue_id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    issue_id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: PatchLavaflowIssueBody,

) -> Response[Any | Error]:
    """ Archive or restore a LavaFlow issue

     Changes only board visibility. Set archived to true to move an eligible
    issue to board history or false to restore a manually archived issue.
    An active run or an open pull request prevents archiving. The issue and
    its runs remain readable. The project owner must be signed in.

    Args:
        issue_id (UUID):
        body (PatchLavaflowIssueBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """


    kwargs = request_kwargs(
        issue_id=issue_id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return build_response(client=client, response=response)

async def asyncio(
    issue_id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: PatchLavaflowIssueBody,

) -> Any | Error | None:
    """ Archive or restore a LavaFlow issue

     Changes only board visibility. Set archived to true to move an eligible
    issue to board history or false to restore a manually archived issue.
    An active run or an open pull request prevents archiving. The issue and
    its runs remain readable. The project owner must be signed in.

    Args:
        issue_id (UUID):
        body (PatchLavaflowIssueBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """


    return (await asyncio_detailed(
        issue_id=issue_id,
client=client,
body=body,

    )).parsed
