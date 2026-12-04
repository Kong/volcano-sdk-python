from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.create_git_deployment_run_request import CreateGitDeploymentRunRequest
from ...models.error import Error
from ...models.git_deployment_run import GitDeploymentRun
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def request_kwargs(
    id: UUID | str,
    *,
    body: CreateGitDeploymentRunRequest | Unset = UNSET,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/projects/{id}/git-deployment-runs".format(id=quote(str(id), safe=""),),
    }

    
    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | GitDeploymentRun | None:
    if response.status_code == 202:
        response_202 = GitDeploymentRun.from_dict(response.json())



        return response_202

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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())



        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())



        return response_429

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())



        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | GitDeploymentRun]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: CreateGitDeploymentRunRequest | Unset = UNSET,

) -> Response[Error | GitDeploymentRun]:
    """ Deploy the production branch now

     Queues a deployment run of the current head of the project's
    production branch, exactly as a push of that commit would: the run
    snapshots the project's Git deploy settings, supersedes a queued older
    run, and is deployed by the same worker. Volcano reads the head
    through the project owner's GitHub connection.

    The run is queued even when `auto_deploy_enabled` is off: that setting
    decides whether a push deploys on its own, and this is an explicit
    request.

    `force: true` deploys every configured function and frontend, even one
    the `skip_unchanged` setting would leave on its current deployment; the
    returned run then reports `skip_unchanged: false`.

    Each request reads GitHub with the project owner's token and counts
    against the owner-token budget described under `429`.

    Safe to retry. While a run for the same commit is queued or running,
    the request queues nothing and returns that run, as a redelivered push
    would. A forced request is refused with `git_deployment_run_in_progress`
    instead when that run skips unchanged resources; retry once it ends.

    Args:
        id (UUID):
        body (CreateGitDeploymentRunRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GitDeploymentRun]
     """


    kwargs = request_kwargs(
        id=id,
body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return build_response(client=client, response=response)

def sync(
    id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: CreateGitDeploymentRunRequest | Unset = UNSET,

) -> Error | GitDeploymentRun | None:
    """ Deploy the production branch now

     Queues a deployment run of the current head of the project's
    production branch, exactly as a push of that commit would: the run
    snapshots the project's Git deploy settings, supersedes a queued older
    run, and is deployed by the same worker. Volcano reads the head
    through the project owner's GitHub connection.

    The run is queued even when `auto_deploy_enabled` is off: that setting
    decides whether a push deploys on its own, and this is an explicit
    request.

    `force: true` deploys every configured function and frontend, even one
    the `skip_unchanged` setting would leave on its current deployment; the
    returned run then reports `skip_unchanged: false`.

    Each request reads GitHub with the project owner's token and counts
    against the owner-token budget described under `429`.

    Safe to retry. While a run for the same commit is queued or running,
    the request queues nothing and returns that run, as a redelivered push
    would. A forced request is refused with `git_deployment_run_in_progress`
    instead when that run skips unchanged resources; retry once it ends.

    Args:
        id (UUID):
        body (CreateGitDeploymentRunRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GitDeploymentRun
     """


    return sync_detailed(
        id=id,
client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: CreateGitDeploymentRunRequest | Unset = UNSET,

) -> Response[Error | GitDeploymentRun]:
    """ Deploy the production branch now

     Queues a deployment run of the current head of the project's
    production branch, exactly as a push of that commit would: the run
    snapshots the project's Git deploy settings, supersedes a queued older
    run, and is deployed by the same worker. Volcano reads the head
    through the project owner's GitHub connection.

    The run is queued even when `auto_deploy_enabled` is off: that setting
    decides whether a push deploys on its own, and this is an explicit
    request.

    `force: true` deploys every configured function and frontend, even one
    the `skip_unchanged` setting would leave on its current deployment; the
    returned run then reports `skip_unchanged: false`.

    Each request reads GitHub with the project owner's token and counts
    against the owner-token budget described under `429`.

    Safe to retry. While a run for the same commit is queued or running,
    the request queues nothing and returns that run, as a redelivered push
    would. A forced request is refused with `git_deployment_run_in_progress`
    instead when that run skips unchanged resources; retry once it ends.

    Args:
        id (UUID):
        body (CreateGitDeploymentRunRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GitDeploymentRun]
     """


    kwargs = request_kwargs(
        id=id,
body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return build_response(client=client, response=response)

async def asyncio(
    id: UUID | str,
    *,
    client: AuthenticatedClient,
    body: CreateGitDeploymentRunRequest | Unset = UNSET,

) -> Error | GitDeploymentRun | None:
    """ Deploy the production branch now

     Queues a deployment run of the current head of the project's
    production branch, exactly as a push of that commit would: the run
    snapshots the project's Git deploy settings, supersedes a queued older
    run, and is deployed by the same worker. Volcano reads the head
    through the project owner's GitHub connection.

    The run is queued even when `auto_deploy_enabled` is off: that setting
    decides whether a push deploys on its own, and this is an explicit
    request.

    `force: true` deploys every configured function and frontend, even one
    the `skip_unchanged` setting would leave on its current deployment; the
    returned run then reports `skip_unchanged: false`.

    Each request reads GitHub with the project owner's token and counts
    against the owner-token budget described under `429`.

    Safe to retry. While a run for the same commit is queued or running,
    the request queues nothing and returns that run, as a redelivered push
    would. A forced request is refused with `git_deployment_run_in_progress`
    instead when that run skips unchanged resources; retry once it ends.

    Args:
        id (UUID):
        body (CreateGitDeploymentRunRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GitDeploymentRun
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
