from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.error import Error
from ...models.list_lavaflow_issues_view import check_list_lavaflow_issues_view
from ...models.list_lavaflow_issues_view import ListLavaflowIssuesView
from ...models.paginated_lavaflow_project_issues import PaginatedLavaflowProjectIssues
from ...types import UNSET, Unset
from typing import cast
from uuid import UUID



def request_kwargs(
    *,
    project_id: UUID | str,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    issue_id: UUID | str | Unset = UNSET,
    finished: bool | Unset = UNSET,
    view: ListLavaflowIssuesView | Unset = UNSET,
    live: bool | Unset = UNSET,

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    json_project_id = str(project_id)
    params["project_id"] = json_project_id

    params["limit"] = limit

    params["cursor"] = cursor

    json_issue_id: str | Unset = UNSET
    if not isinstance(issue_id, Unset):
        json_issue_id = str(issue_id)
    params["issue_id"] = json_issue_id

    params["finished"] = finished

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view

    params["view"] = json_view

    params["live"] = live


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/lavaflow/issues",
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Error | PaginatedLavaflowProjectIssues | None:
    if response.status_code == 200:
        response_200 = PaginatedLavaflowProjectIssues.from_dict(response.json())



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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Error | PaginatedLavaflowProjectIssues]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    project_id: UUID | str,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    issue_id: UUID | str | Unset = UNSET,
    finished: bool | Unset = UNSET,
    view: ListLavaflowIssuesView | Unset = UNSET,
    live: bool | Unset = UNSET,

) -> Response[Error | PaginatedLavaflowProjectIssues]:
    """ List LavaFlow issues

     Lists a project's issues that LavaFlow has taken on, including written
    requests awaiting their first run. Results are ordered by recent workflow
    activity. An issue appears once, with its current state and latest run.
    Set view to read current work, recent finished issues, or board history.
    Without view, finished selects finished issues instead of active issues.
    Use issue_id to read one matching issue regardless of board visibility.
    An authorized user can request a Realtime grant for issue-change
    notices with live=true where supported.

    Args:
        project_id (UUID):
        limit (int | Unset):
        cursor (str | Unset):
        issue_id (UUID | Unset):
        finished (bool | Unset):
        view (ListLavaflowIssuesView | Unset):
        live (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedLavaflowProjectIssues]
     """


    kwargs = request_kwargs(
        project_id=project_id,
limit=limit,
cursor=cursor,
issue_id=issue_id,
finished=finished,
view=view,
live=live,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient,
    project_id: UUID | str,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    issue_id: UUID | str | Unset = UNSET,
    finished: bool | Unset = UNSET,
    view: ListLavaflowIssuesView | Unset = UNSET,
    live: bool | Unset = UNSET,

) -> Error | PaginatedLavaflowProjectIssues | None:
    """ List LavaFlow issues

     Lists a project's issues that LavaFlow has taken on, including written
    requests awaiting their first run. Results are ordered by recent workflow
    activity. An issue appears once, with its current state and latest run.
    Set view to read current work, recent finished issues, or board history.
    Without view, finished selects finished issues instead of active issues.
    Use issue_id to read one matching issue regardless of board visibility.
    An authorized user can request a Realtime grant for issue-change
    notices with live=true where supported.

    Args:
        project_id (UUID):
        limit (int | Unset):
        cursor (str | Unset):
        issue_id (UUID | Unset):
        finished (bool | Unset):
        view (ListLavaflowIssuesView | Unset):
        live (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedLavaflowProjectIssues
     """


    return sync_detailed(
        client=client,
project_id=project_id,
limit=limit,
cursor=cursor,
issue_id=issue_id,
finished=finished,
view=view,
live=live,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    project_id: UUID | str,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    issue_id: UUID | str | Unset = UNSET,
    finished: bool | Unset = UNSET,
    view: ListLavaflowIssuesView | Unset = UNSET,
    live: bool | Unset = UNSET,

) -> Response[Error | PaginatedLavaflowProjectIssues]:
    """ List LavaFlow issues

     Lists a project's issues that LavaFlow has taken on, including written
    requests awaiting their first run. Results are ordered by recent workflow
    activity. An issue appears once, with its current state and latest run.
    Set view to read current work, recent finished issues, or board history.
    Without view, finished selects finished issues instead of active issues.
    Use issue_id to read one matching issue regardless of board visibility.
    An authorized user can request a Realtime grant for issue-change
    notices with live=true where supported.

    Args:
        project_id (UUID):
        limit (int | Unset):
        cursor (str | Unset):
        issue_id (UUID | Unset):
        finished (bool | Unset):
        view (ListLavaflowIssuesView | Unset):
        live (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PaginatedLavaflowProjectIssues]
     """


    kwargs = request_kwargs(
        project_id=project_id,
limit=limit,
cursor=cursor,
issue_id=issue_id,
finished=finished,
view=view,
live=live,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient,
    project_id: UUID | str,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    issue_id: UUID | str | Unset = UNSET,
    finished: bool | Unset = UNSET,
    view: ListLavaflowIssuesView | Unset = UNSET,
    live: bool | Unset = UNSET,

) -> Error | PaginatedLavaflowProjectIssues | None:
    """ List LavaFlow issues

     Lists a project's issues that LavaFlow has taken on, including written
    requests awaiting their first run. Results are ordered by recent workflow
    activity. An issue appears once, with its current state and latest run.
    Set view to read current work, recent finished issues, or board history.
    Without view, finished selects finished issues instead of active issues.
    Use issue_id to read one matching issue regardless of board visibility.
    An authorized user can request a Realtime grant for issue-change
    notices with live=true where supported.

    Args:
        project_id (UUID):
        limit (int | Unset):
        cursor (str | Unset):
        issue_id (UUID | Unset):
        finished (bool | Unset):
        view (ListLavaflowIssuesView | Unset):
        live (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PaginatedLavaflowProjectIssues
     """


    return (await asyncio_detailed(
        client=client,
project_id=project_id,
limit=limit,
cursor=cursor,
issue_id=issue_id,
finished=finished,
view=view,
live=live,

    )).parsed
