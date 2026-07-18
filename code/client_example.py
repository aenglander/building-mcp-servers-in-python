"""
A minimal MCP client (STDIO) — how a host connects to your server.

It spawns mcp_server.py, performs the initialize handshake, lists the tools,
and calls add_numbers. No LLM required — this is the same path the MCP
Inspector uses to talk to your server.

Run: python client_example.py
"""
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> None:
    server = StdioServerParameters(command="python", args=["mcp_server.py"])

    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            # 1) initialize — capability handshake
            await session.initialize()

            # 2) tools/list — discovery
            tools = (await session.list_tools()).tools
            print("Tools on the server:")
            for t in tools:
                print(f"  - {t.name}: {t.description}")

            # 3) tools/call — invoke by name with arguments
            result = await session.call_tool("add_numbers", {"a": 2, "b": 3})
            text = result.content[0].text if result.content else "(no result)"
            print(f"\nadd_numbers(2, 3) -> {text}")


if __name__ == "__main__":
    asyncio.run(main())
