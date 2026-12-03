
"""Chapter 1 lab client: connect, list tools, call add(7, 5)."""

import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

SERVER_URL = "http://127.0.0.1:8000/mcp"


async def main():
    async with streamable_http_client(SERVER_URL) as (read, write):
        async with ClientSession(read, write) as session:

            # Initialize MCP connection
            await session.initialize()
            print("Connected to MCP server!")

            # List available tools
            tools = await session.list_tools()
            print("Tools:", [tool.name for tool in tools.tools])

            # Call the add tool
            result = await session.call_tool(
                "add",
                {"a": 7, "b": 5}
            )

            print("add(7, 5) =", result.content[0].text)


# Spyder already has a running asyncio event loop
if __name__ == "__main__":
    asyncio.create_task(main())
