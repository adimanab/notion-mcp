import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from src.app import app

async def main():
    """Simple agent loop: User → LLM → tool (if needed) → final answer."""
    print("Agent Started\n")

    server_params = StdioServerParameters(
        command="python",
        args=["src/mcp_servers/gmail_server.py"],  # your MCP server
    )

    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            response = await session.list_tools()
            tools = [{
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description or "",
                    "parameters": tool.inputSchema or {
                        "type": "object",
                        "properties": {}
                    }
                }
            } for tool in response.tools]


            messages = [{
                "role": "system",
                "content": "You are a helpful agent who helps the user for basic queries and resolve user requirements by using the tools given access to. Keep a warm and friendly tone."
            }]

            session.tools = tools
            session.messages = messages
            

            # the main terminal application
            await app(session)


if __name__ == "__main__":
    asyncio.run(main())
