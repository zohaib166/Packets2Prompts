"""Chapter 1 lab server: a minimal MCP server with one tool."""

import asyncio
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("campus-tools")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers and return the sum."""
    return a + b


async def main():
    await mcp.run_streamable_http_async()


# Spyder already has a running asyncio event loop.
if __name__ == "__main__":
    asyncio.create_task(main())
    print("MCP server starting...")