import os
from typing import Any
from urllib.parse import quote

import httpx
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP


load_dotenv()


def _env(name: str, default: str = "") -> str:
    return os.environ.get(name, default)


def _youtrack_url() -> str:
    return _env("YOUTRACK_URL", "").rstrip("/")


def _youtrack_token() -> str:
    return _env("YOUTRACK_TOKEN", "")


def _scope_query() -> str:
    return _env("YOUTRACK_SCOPE_QUERY", "#{Support scope}")


# READ-ONLY client: only GET requests are allowed.
class ReadOnlyClient(httpx.AsyncClient):
    async def post(self, *a: Any, **kw: Any) -> Any:  # pragma: no cover
        raise PermissionError("YouTrack MCP is READ-ONLY. POST requests are forbidden.")

    async def put(self, *a: Any, **kw: Any) -> Any:  # pragma: no cover
        raise PermissionError("YouTrack MCP is READ-ONLY. PUT requests are forbidden.")

    async def patch(self, *a: Any, **kw: Any) -> Any:  # pragma: no cover
        raise PermissionError("YouTrack MCP is READ-ONLY. PATCH requests are forbidden.")

    async def delete(self, *a: Any, **kw: Any) -> Any:  # pragma: no cover
        raise PermissionError("YouTrack MCP is READ-ONLY. DELETE requests are forbidden.")


def _auth_headers() -> dict[str, str]:
    token = _youtrack_token()
    if not token:
        raise RuntimeError("Missing env var: YOUTRACK_TOKEN")
    return {"Authorization": f"Bearer {token}"}


def _fields_base() -> str:
    # Keep fields modest to avoid huge payloads.
    return (
        "idReadable,summary,created,updated,"
        "reporter(fullName,login),"
        "assignee(fullName,login),"
        "priority(name),"
        "state(name),"
        "type(name),"
        "tags(name),"
        "customFields(name,value(name,fullName,login,presentation))"
    )


mcp = FastMCP("youtrack")


@mcp.tool()
async def list_scope_tickets(limit: int = 50) -> list[dict[str, Any]]:
    """
    List tickets from the configured YouTrack scope query (read-only).
    Returns compact issue objects with common fields.
    """
    base = _youtrack_url()
    if not base:
        raise RuntimeError("Missing env var: YOUTRACK_URL")

    q = _scope_query()
    url = (
        f"{base}/api/issues"
        f"?query={quote(q)}"
        f"&$top={int(limit)}"
        f"&fields={quote(_fields_base())}"
    )

    async with ReadOnlyClient(headers=_auth_headers(), timeout=30.0) as client:
        r = await client.get(url)
        r.raise_for_status()
        return r.json()


@mcp.tool()
async def get_ticket_details(ticket_id: str) -> dict[str, Any]:
    """
    Get full details for a ticket by id (e.g., SH_SUP-67357).
    """
    base = _youtrack_url()
    if not base:
        raise RuntimeError("Missing env var: YOUTRACK_URL")

    fields = _fields_base() + ",description,descriptionHtml"
    url = f"{base}/api/issues/{quote(ticket_id)}?fields={quote(fields)}"

    async with ReadOnlyClient(headers=_auth_headers(), timeout=30.0) as client:
        r = await client.get(url)
        r.raise_for_status()
        return r.json()


@mcp.tool()
async def get_ticket_comments(ticket_id: str, limit: int = 200) -> list[dict[str, Any]]:
    """
    Get comments for a ticket by id (read-only).
    """
    base = _youtrack_url()
    if not base:
        raise RuntimeError("Missing env var: YOUTRACK_URL")

    fields = "id,text,textPreview,created,updated,author(fullName,login)"
    url = (
        f"{base}/api/issues/{quote(ticket_id)}/comments"
        f"?$top={int(limit)}"
        f"&fields={quote(fields)}"
    )

    async with ReadOnlyClient(headers=_auth_headers(), timeout=30.0) as client:
        r = await client.get(url)
        r.raise_for_status()
        return r.json()


if __name__ == "__main__":
    mcp.run()

