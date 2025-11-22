import asyncio
from modelcontextprotocol.client.stdio import stdio_client
from modelcontextprotocol.client.session import ClientSession
from modelcontextprotocol.client.stdio import StdioServerParameters

class MCPClient:
    async def run(self):
        params = StdioServerParameters(command="python", args=["mcp_server.py"])
        stdio, write = await stdio_client(params)

        async with ClientSession(stdio, write) as session:
            tools = await session.list_tools()
            print("Connected tools:")
            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description}")
            
            for test_id in range(1, 51):
                response = await session.call_tool("csv_test_data", {"test_id": str(test_id)})
                if response.isError:
                    print(f"Test ID {test_id}: Error - {response.content[0].text}")
                else:
                    print(f"Test ID {test_id}: {response.content[0].text}")

if __name__ == "__main__":
    client = MCPClient()
    asyncio.run(client.run())
