# YouTrack MCP (read-only)

Local MCP server for Cursor: lists and reads YouTrack issues via the REST API. **Only GET requests** are allowed (no ticket edits from this server).

## Setup

1. Create a **dedicated** virtual environment in this folder (avoids clashes with other projects on your machine):

```powershell
cd mcp-youtrack
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Copy environment variables (create `.env` in this folder):

| Variable | Description |
|----------|-------------|
| `YOUTRACK_URL` | Base URL, e.g. `https://your-company.youtrack.cloud` |
| `YOUTRACK_TOKEN` | Permanent token with read access to issues |
| `YOUTRACK_SCOPE_QUERY` | Optional. Default: `#{Support scope}` |

3. Run the server (stdio, for MCP clients):

```powershell
python server.py
```

### Cursor

In **Cursor Settings → MCP**, add a server (stdio), for example:

- **Command:** full path to `.venv\Scripts\python.exe` in this folder  
- **Args:** `server.py`  
- **Environment:** `YOUTRACK_URL`, `YOUTRACK_TOKEN` (and optionally `YOUTRACK_SCOPE_QUERY`)

Working directory should be the `mcp-youtrack` folder so imports resolve.

## Requirements

See `requirements.txt`. Do not commit the `venv/` folder.
