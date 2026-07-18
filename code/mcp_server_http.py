"""
The SAME server, exposed remotely over Streamable HTTP.

The tool definitions are identical to mcp_server.py — only how the server is
RUN changes. This is the "to production" step from the talk.

Run directly:            python mcp_server_http.py
Or under a real server:  uvicorn mcp_server_http:app --host 0.0.0.0 --port 8000

The server listens at http://<host>:8000/mcp
"""
from mcp.server.fastmcp import FastMCP

from shared_tools import add_numbers as _add, get_time as _time

mcp = FastMCP(name="example-tools", host="0.0.0.0", port=8000)


@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers together."""
    return _add(a, b)


@mcp.tool()
def get_time() -> str:
    """Get the current time."""
    return _time()


# ASGI app — mount this in FastAPI/Starlette or serve it with uvicorn/gunicorn.
app = mcp.streamable_http_app()


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
