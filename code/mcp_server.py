"""
MCP Server (FastMCP) — the high-level, decorator-based API.

The @mcp.tool() decorator registers each function AND generates its JSON
Schema from the type hints + docstring. This is the "ten-line server" from
the talk.

Run locally over STDIO:   python mcp_server.py
Explore in the Inspector: mcp dev mcp_server.py
"""
from mcp.server.fastmcp import FastMCP

from shared_tools import add_numbers as _add, get_time as _time

mcp = FastMCP(name="example-tools")


@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers together."""
    return _add(a, b)


@mcp.tool()
def get_time() -> str:
    """Get the current time."""
    return _time()


if __name__ == "__main__":
    # STDIO transport: the client spawns this process and talks over the pipes.
    mcp.run()
