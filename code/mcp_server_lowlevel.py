"""
The SAME server, written against the LOW-LEVEL SDK.

This is what FastMCP generates for you from the decorators: you register the
list_tools and call_tool handlers yourself, and you own the schema and the
dispatch. Useful when you need dynamic tool lists or custom capabilities.

Run over STDIO: python mcp_server_lowlevel.py
"""
import asyncio

import mcp.types as types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

from shared_tools import add_numbers, get_time

server = Server("example-tools")


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    """Advertise the tools — this is the schema FastMCP would have inferred."""
    return [
        types.Tool(
            name="add_numbers",
            description="Add two numbers together.",
            inputSchema={
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                },
                "required": ["a", "b"],
            },
        ),
        types.Tool(
            name="get_time",
            description="Get the current time.",
            inputSchema={"type": "object", "properties": {}},
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    """Dispatch by name, run the logic, wrap the result in a content block."""
    if name == "add_numbers":
        result = add_numbers(arguments["a"], arguments["b"])
    elif name == "get_time":
        result = get_time()
    else:
        raise ValueError(f"Unknown tool: {name}")
    return [types.TextContent(type="text", text=str(result))]


async def main() -> None:
    async with stdio_server() as (read, write):
        await server.run(read, write, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
