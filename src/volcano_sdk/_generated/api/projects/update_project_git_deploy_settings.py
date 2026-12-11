from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.project_git_deploy_settings import ProjectGitDeploySettings
from ...models.update_project_git_deploy_settings_request import UpdateProjectGitDeploySettingsRequest
from typing import cast
from uuid import UUID



def request_kwargs(
    id: UUID | str,
    *,
    body: UpdateProjectGitDeploySettingsRequest,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/projects/{id}/git-deploy-settings".format(id=quote(str(id), safe=""),),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | ProjectGitDeploySettings | None:
    if response.status_code == 200:
        response_200 = ProjectGitDeploySettings.from_dict(response.json())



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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | ProjectGitDeploySettings]:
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
    body: UpdateProjectGitDeploySettingsRequest,

) -> Response[Error | ProjectGitDeploySettings]:
    """ Update a project's Git auto-deploy settings

     Full replace of the project's Git auto-deploy settings: what a push to
    the connected repo's production branch deploys.

    Connecting a repository sets auto_deploy_enabled and deploy_functions
    to true for a project that has never called this endpoint, so a push
    deploys without any further setup. Once these settings have been saved
    here they are the project's own: connecting, rebinding, disconnecting
    and reconnecting all leave them untouched, including when they were
    saved before any repository was connected. Frontend settings are off
    until set here; the frontend need not exist when they are saved, since
    frontend_name is resolved at deploy time.

    apply_migrations and skip_unchanged are the exceptions to the full
    replace: omitting either leaves its saved value unchanged.
    apply_migrations is off until set here; skip_unchanged is on.

    Args:
        id (UUID):
        body (UpdateProjectGitDeploySettingsRequest): Full replace of a project's Git auto-deploy
            settings, except apply_migrations and skip_unchanged, which keep their saved values when
            omitted.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProjectGitDeploySettings]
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
    body: UpdateProjectGitDeploySettingsRequest,

) -> Error | ProjectGitDeploySettings | None:
    """ Update a project's Git auto-deploy settings

     Full replace of the project's Git auto-deploy settings: what a push to
    the connected repo's production branch deploys.

    Connecting a repository sets auto_deploy_enabled and deploy_functions
    to true for a project that has never called this endpoint, so a push
    deploys without any further setup. Once these settings have been saved
    here they are the project's own: connecting, rebinding, disconnecting
    and reconnecting all leave them untouched, including when they were
    saved before any repository was connected. Frontend settings are off
    until set here; the frontend need not exist when they are saved, since
    frontend_name is resolved at deploy time.

    apply_migrations and skip_unchanged are the exceptions to the full
    replace: omitting either leaves its saved value unchanged.
    apply_migrations is off until set here; skip_unchanged is on.

    Args:
        id (UUID):
        body (UpdateProjectGitDeploySettingsRequest): Full replace of a project's Git auto-deploy
            settings, except apply_migrations and skip_unchanged, which keep their saved values when
            omitted.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProjectGitDeploySettings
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
    body: UpdateProjectGitDeploySettingsRequest,

) -> Response[Error | ProjectGitDeploySettings]:
    """ Update a project's Git auto-deploy settings

     Full replace of the project's Git auto-deploy settings: what a push to
    the connected repo's production branch deploys.

    Connecting a repository sets auto_deploy_enabled and deploy_functions
    to true for a project that has never called this endpoint, so a push
    deploys without any further setup. Once these settings have been saved
    here they are the project's own: connecting, rebinding, disconnecting
    and reconnecting all leave them untouched, including when they were
    saved before any repository was connected. Frontend settings are off
    until set here; the frontend need not exist when they are saved, since
    frontend_name is resolved at deploy time.

    apply_migrations and skip_unchanged are the exceptions to the full
    replace: omitting either leaves its saved value unchanged.
    apply_migrations is off until set here; skip_unchanged is on.

    Args:
        id (UUID):
        body (UpdateProjectGitDeploySettingsRequest): Full replace of a project's Git auto-deploy
            settings, except apply_migrations and skip_unchanged, which keep their saved values when
            omitted.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProjectGitDeploySettings]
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
    body: UpdateProjectGitDeploySettingsRequest,

) -> Error | ProjectGitDeploySettings | None:
    """ Update a project's Git auto-deploy settings

     Full replace of the project's Git auto-deploy settings: what a push to
    the connected repo's production branch deploys.

    Connecting a repository sets auto_deploy_enabled and deploy_functions
    to true for a project that has never called this endpoint, so a push
    deploys without any further setup. Once these settings have been saved
    here they are the project's own: connecting, rebinding, disconnecting
    and reconnecting all leave them untouched, including when they were
    saved before any repository was connected. Frontend settings are off
    until set here; the frontend need not exist when they are saved, since
    frontend_name is resolved at deploy time.

    apply_migrations and skip_unchanged are the exceptions to the full
    replace: omitting either leaves its saved value unchanged.
    apply_migrations is off until set here; skip_unchanged is on.

    Args:
        id (UUID):
        body (UpdateProjectGitDeploySettingsRequest): Full replace of a project's Git auto-deploy
            settings, except apply_migrations and skip_unchanged, which keep their saved values when
            omitted.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProjectGitDeploySettings
     """


    return (await asyncio_detailed(
        id=id,
client=client,
body=body,

    )).parsed
