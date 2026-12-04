from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.lavaflow_issue_prompt_create import LavaflowIssuePromptCreate
from ...models.lavaflow_issue_prompts import LavaflowIssuePrompts
from typing import cast



def request_kwargs(
    *,
    body: LavaflowIssuePromptCreate,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/lavaflow/issue-prompts",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | LavaflowIssuePrompts | None:
    if response.status_code == 201:
        response_201 = LavaflowIssuePrompts.from_dict(response.json())



        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())



        return response_400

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | LavaflowIssuePrompts]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: LavaflowIssuePromptCreate,

) -> Response[Error | LavaflowIssuePrompts]:
    """ Send a follow-up on a written issue

     Adds a message to the issue. LavaFlow picks it up while working, uses it
    to update an open pull request, or starts work again. The conversation
    closes when the pull request merges. Use the version you read to guard
    against submitting the same message twice.

    Args:
        body (LavaflowIssuePromptCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LavaflowIssuePrompts]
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
    body: LavaflowIssuePromptCreate,

) -> Error | LavaflowIssuePrompts | None:
    """ Send a follow-up on a written issue

     Adds a message to the issue. LavaFlow picks it up while working, uses it
    to update an open pull request, or starts work again. The conversation
    closes when the pull request merges. Use the version you read to guard
    against submitting the same message twice.

    Args:
        body (LavaflowIssuePromptCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LavaflowIssuePrompts
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: LavaflowIssuePromptCreate,

) -> Response[Error | LavaflowIssuePrompts]:
    """ Send a follow-up on a written issue

     Adds a message to the issue. LavaFlow picks it up while working, uses it
    to update an open pull request, or starts work again. The conversation
    closes when the pull request merges. Use the version you read to guard
    against submitting the same message twice.

    Args:
        body (LavaflowIssuePromptCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LavaflowIssuePrompts]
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
    body: LavaflowIssuePromptCreate,

) -> Error | LavaflowIssuePrompts | None:
    """ Send a follow-up on a written issue

     Adds a message to the issue. LavaFlow picks it up while working, uses it
    to update an open pull request, or starts work again. The conversation
    closes when the pull request merges. Use the version you read to guard
    against submitting the same message twice.

    Args:
        body (LavaflowIssuePromptCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LavaflowIssuePrompts
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
